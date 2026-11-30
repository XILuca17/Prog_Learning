// Sandbox per eseguire il codice dell'utente sul computer.
//  - macOS: sandbox-exec (Seatbelt): niente rete, niente lettura di /Users e /Volumes
//    (tranne cartella di lavoro e toolchain), scrittura solo nella cartella di lavoro e nei temporanei.
//  - Linux: namespace (unshare): niente rete, /home /root /tmp /mnt /media nascosti,
//    processo finale in un namespace utente annidato (i mount non si possono smontare).
// Limiti: tempo (kill del gruppo di processi), memoria (RSS totale), dimensione output.
// Se nessuna sandbox è disponibile, il runner si rifiuta di eseguire (salvo --senza-sandbox).
import { spawn, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const HOME = os.homedir();
const OUTPUT_LIMIT = 256 * 1024;

// Cartelle di toolchain che possono trovarsi nella home (lettura consentita).
const TOOLCHAIN_HOME_DIRS = ['.rustup', '.cargo', '.sdkman', '.dotnet', '.konan', '.jdks', '.swiftpm', 'Library/Java', 'Library/Developer/Toolchains', '.local/share/swiftly', '.asdf', '.nix-profile'];

export function detectSandbox({ allowUnsafe = false } = {}) {
  if (process.platform === 'darwin') {
    if (fs.existsSync('/usr/bin/sandbox-exec')) return { kind: 'macos-seatbelt', label: 'macOS sandbox-exec (Seatbelt)' };
  } else if (process.platform === 'linux') {
    const r = spawnSync('unshare', ['--user', '--map-root-user', '--net', '--mount', '--pid', '--fork', '--', 'sh', '-c', 'mount -t tmpfs tmpfs /mnt 2>/dev/null || mount -t tmpfs tmpfs /tmp && unshare --user true && echo ok'], { encoding: 'utf8', timeout: 5000 });
    if (r.stdout && r.stdout.includes('ok')) return { kind: 'linux-namespaces', label: 'Linux namespace (unshare)' };
  }
  if (allowUnsafe) return { kind: 'none', label: 'NESSUNA (--senza-sandbox)' };
  return null;
}

function extraReadDirs(extra = []) {
  return [...TOOLCHAIN_HOME_DIRS.map((d) => path.join(HOME, d)), ...extra].filter((d) => fs.existsSync(d)).map((d) => fs.realpathSync(d));
}

function seatbeltProfile() {
  return `(version 1)
(allow default)
(deny network*)
(deny file-read* (subpath "/Users") (subpath "/Volumes"))
(allow file-read-metadata)
(allow file-read* (subpath (param "WORK")))
(allow file-read* (param-subpaths))
(deny file-write*)
(allow file-write*
  (subpath (param "WORK"))
  (subpath "/private/var/folders")
  (literal "/dev/null") (literal "/dev/zero") (literal "/dev/dtracehelper")
  (regex #"^/dev/tty") (regex #"^/dev/fd/"))
`;
}

function buildMacCommand(cmd, args, work, readDirs) {
  // sandbox-exec non supporta liste di parametri: generiamo le regole delle toolchain.
  const toolRules = readDirs.map((d) => `(subpath ${JSON.stringify(d)})`).join(' ');
  const profile = seatbeltProfile().replace('(allow file-read* (param-subpaths))', toolRules ? `(allow file-read* ${toolRules})` : '');
  return { cmd: '/usr/bin/sandbox-exec', args: ['-p', profile, '-D', `WORK=${work}`, cmd, ...args] };
}

const LINUX_SCRIPT = `
set -e
mount --make-rprivate /
S=$(mktemp -d /dev/shm/pcsb.XXXXXX 2>/dev/null || mktemp -d /run/pcsb.XXXXXX)
mount -t tmpfs tmpfs "$S"
mkdir -p "$S/work"; mount --bind "$PC_WORK" "$S/work"
i=0
for d in $PC_KEEP; do i=$((i+1)); mkdir -p "$S/k$i"; mount --rbind "$d" "$S/k$i"; done
for d in /home /root /tmp /mnt /media /srv /var/tmp /run/user; do [ -d "$d" ] && mount -t tmpfs -o size=512m tmpfs "$d" || true; done
i=0
for d in $PC_KEEP; do i=$((i+1)); mkdir -p "$d"; mount --rbind "$S/k$i" "$d"; done
mkdir -p "$PC_WORK"; mount --bind "$S/work" "$PC_WORK"
cd "$PC_WORK"
exec unshare --user -- "$@"
`;

function buildLinuxCommand(cmd, args, work, readDirs) {
  const keep = readDirs.filter((d) => /^\/(home|root|tmp|mnt|media|srv|var\/tmp)(\/|$)/.test(d) && !work.startsWith(d));
  return {
    cmd: 'unshare',
    args: ['--user', '--map-root-user', '--net', '--mount', '--pid', '--fork', '--kill-child', '--', 'sh', '-c', LINUX_SCRIPT, 'pcsb', cmd, ...args],
    env: { PC_WORK: work, PC_KEEP: keep.join(' ') },
  };
}

/** Somma l'RSS (KB) di tutti i processi del gruppo. */
function groupRssKB(pgid) {
  const r = spawnSync('ps', ['-A', '-o', 'pgid=,rss='], { encoding: 'utf8' });
  if (r.status !== 0) return 0;
  let tot = 0;
  for (const line of r.stdout.split('\n')) {
    const [g, rss] = line.trim().split(/\s+/).map(Number);
    if (g === pgid) tot += rss || 0;
  }
  return tot;
}

/**
 * Esegue un comando in sandbox.
 * opts: { cwd, env, timeoutMs, memoryMB, stdin, sandbox, readDirs }
 */
export function runSandboxed(cmd, args, opts) {
  const { cwd, timeoutMs = 10000, memoryMB = 1024, stdin = '', sandbox, readDirs = [] } = opts;
  const dirs = extraReadDirs(readDirs);
  let spec = { cmd, args, env: {} };
  if (sandbox.kind === 'macos-seatbelt') spec = buildMacCommand(cmd, args, cwd, dirs);
  else if (sandbox.kind === 'linux-namespaces') spec = buildLinuxCommand(cmd, args, cwd, dirs);
  const env = { ...opts.env, ...spec.env };
  return new Promise((resolve) => {
    const t0 = Date.now();
    const child = spawn(spec.cmd, spec.args, { cwd, env, detached: true, stdio: ['pipe', 'pipe', 'pipe'] });
    let stdout = '';
    let stderr = '';
    let killedFor = null;
    const kill = (why) => {
      if (killedFor) return;
      killedFor = why;
      try {
        process.kill(-child.pid, 'SIGKILL');
      } catch {
        try { child.kill('SIGKILL'); } catch { /* già terminato */ }
      }
    };
    child.stdout.on('data', (d) => {
      stdout += d;
      if (stdout.length > OUTPUT_LIMIT) kill('output');
    });
    child.stderr.on('data', (d) => {
      stderr += d;
      if (stderr.length > OUTPUT_LIMIT) kill('output');
    });
    child.stdin.on('error', () => {});
    child.stdin.end(stdin);
    const timer = setTimeout(() => kill('timeout'), timeoutMs);
    const mem = setInterval(() => {
      if (groupRssKB(child.pid) > memoryMB * 1024) kill('memory');
    }, 200);
    child.on('error', (e) => {
      clearTimeout(timer);
      clearInterval(mem);
      resolve({ stdout, stderr: stderr + String(e.message), exitCode: 127, ms: Date.now() - t0 });
    });
    child.on('close', (code, signal) => {
      clearTimeout(timer);
      clearInterval(mem);
      try { process.kill(-child.pid, 'SIGKILL'); } catch { /* ok */ }
      resolve({
        stdout: stdout.slice(0, OUTPUT_LIMIT),
        stderr: stderr.slice(0, OUTPUT_LIMIT),
        exitCode: code ?? (signal ? 128 : 0),
        signal,
        timedOut: killedFor === 'timeout',
        memoryExceeded: killedFor === 'memory',
        outputExceeded: killedFor === 'output',
        ms: Date.now() - t0,
      });
    });
  });
}

export function makeWorkdir() {
  const base = fs.mkdtempSync(path.join(os.tmpdir(), 'pixelcode-'));
  const work = fs.realpathSync(base);
  fs.mkdirSync(path.join(work, 'home'));
  fs.mkdirSync(path.join(work, 'tmp'));
  return work;
}

export function removeWorkdir(dir) {
  try {
    fs.rmSync(dir, { recursive: true, force: true });
  } catch {
    /* ignora */
  }
}
