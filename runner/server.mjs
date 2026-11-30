#!/usr/bin/env node
// Runner locale di PixelCode (Node.js, zero dipendenze).
//  - serve l'app compilata (cartella dist/)
//  - esegue in sandbox Java, C#, Kotlin, Swift, Rust e Bash con le toolchain installate sul Mac
// Uso:
//   node runner/server.mjs              → http://127.0.0.1:5178 (solo questo computer)
//   node runner/server.mjs --lan        → raggiungibile dal telefono sulla stessa rete, con codice di abbinamento
//   node runner/server.mjs --port 6000
import http from 'node:http';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import crypto from 'node:crypto';
import { detectSandbox, runSandboxed, makeWorkdir, removeWorkdir } from './sandbox.mjs';
import { LANGUAGES, cleanEnv, kotlinStdlib } from './languages.mjs';

const argv = process.argv.slice(2);
const opt = (name, def) => {
  const i = argv.indexOf(name);
  return i === -1 ? def : argv[i + 1];
};
const LAN = argv.includes('--lan');
const PORT = Number(opt('--port', process.env.PORT || 5178));
const UNSAFE = argv.includes('--senza-sandbox');
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const DIST = path.join(ROOT, 'dist');
const TOKEN = LAN ? String(crypto.randomInt(100000, 999999)) : '';
const MEMORY_MB = Number(opt('--memoria', 1024));

const sandbox = detectSandbox({ allowUnsafe: UNSAFE });

// ---------- Rilevamento toolchain ----------
let toolchains = {};
function detectAll() {
  const out = {};
  for (const [id, lang] of Object.entries(LANGUAGES)) {
    try {
      const d = lang.detect();
      out[id] = d ? { available: true, ...d } : { available: false, install: lang.install };
    } catch (e) {
      out[id] = { available: false, install: lang.install, error: String(e.message) };
    }
  }
  toolchains = out;
}
detectAll();

// ---------- Esecuzione (una alla volta) ----------
let queue = Promise.resolve();
function enqueue(fn) {
  const p = queue.then(fn, fn);
  queue = p.catch(() => {});
  return p;
}

async function runCode({ language, code, tests, mode, stdin, timeoutMs }) {
  const lang = LANGUAGES[language];
  const tc = toolchains[language];
  if (!lang) return { status: 400, body: { error: `Linguaggio non gestito dal runner: ${language}` } };
  if (!tc?.available) return { status: 200, body: { stdout: '', error: { kind: 'runner', message: `Sul computer manca la toolchain. ${lang.install}` } } };
  if (!sandbox) return { status: 200, body: { stdout: '', error: { kind: 'runner', message: 'Nessuna sandbox disponibile: per sicurezza il runner non esegue codice.' } } };
  const work = makeWorkdir();
  try {
    const prep = lang.prepare({ code, tests, mode }, work);
    if (prep.error) return { status: 200, body: { stdout: '', compileError: { type: 'struttura', message: prep.error, text: prep.error } } };
    for (const [name, content] of Object.entries(prep.files)) fs.writeFileSync(path.join(work, name), content);
    const env = cleanEnv({ HOME: path.join(work, 'home'), TMPDIR: path.join(work, 'tmp'), ...(prep.env || {}) });
    const readDirs = tc.readDirs || [];
    const t0 = Date.now();
    let compileOut = '';
    for (const step of prep.steps) {
      let args = step.args.map((a) => a.replace('__KOTLIN_STDLIB__', kotlinStdlib()));
      const isRun = step.phase === 'run';
      const r = await runSandboxed(step.cmd, args, {
        cwd: work,
        env,
        sandbox,
        readDirs: [...readDirs, ...(language === 'kotlin' ? [path.dirname(kotlinStdlib())] : [])],
        timeoutMs: isRun ? Math.min(timeoutMs || 8000, 15000) : step.timeoutMs || 45000,
        memoryMB: MEMORY_MB,
        stdin: isRun ? stdin || '' : '',
      });
      const strip = (s) => s.replaceAll(work + '/', '').replaceAll(work, '.');
      if (!isRun) {
        compileOut += strip(r.stdout + r.stderr);
        if (r.timedOut) return { status: 200, body: { stdout: '', compileError: { type: 'timeout', message: 'La compilazione ci ha messo troppo.', text: compileOut } } };
        if (r.exitCode !== 0) {
          const loc = lang.errorLine(compileOut, prep.userFile);
          const inTests = !loc && /PixelTests|tests\.sh/.test(compileOut);
          let line = loc?.line ?? null;
          if (line && prep.userLines && line > prep.userLines) line = null;
          return {
            status: 200,
            body: { stdout: '', durationMs: Date.now() - t0, compileError: { type: 'compile', message: loc?.message || compileOut.split('\n').find((l) => /error/i.test(l)) || 'errore di compilazione', line, inTests, text: compileOut.trim() } },
          };
        }
        continue;
      }
      const stderr = strip(r.stderr);
      const body = {
        stdout: strip(r.stdout),
        stderr: (compileOut.trim() ? compileOut.trim() + '\n' : '') + stderr,
        exitCode: r.exitCode,
        timedOut: r.timedOut,
        memoryExceeded: r.memoryExceeded,
        durationMs: Date.now() - t0,
      };
      if (r.outputExceeded) body.error = { type: 'output', message: 'Il programma ha stampato troppo ed è stato fermato (forse un ciclo infinito).' };
      else if (!r.timedOut && !r.memoryExceeded && r.exitCode !== 0) {
        let line = lang.runtimeLine(stderr, prep.userFile);
        if (line && prep.userLines && line > prep.userLines) line = null;
        const firstErr = stderr.split('\n').find((l) => /exception|error|panic|fatal|errore/i.test(l)) || stderr.split('\n').find(Boolean) || `codice di uscita ${r.exitCode}`;
        body.error = { type: 'runtime', message: firstErr.trim(), line, text: stderr.trim() || `Il programma è terminato con codice ${r.exitCode}` };
      }
      return { status: 200, body };
    }
    return { status: 500, body: { error: 'nessun passo di esecuzione' } };
  } finally {
    removeWorkdir(work);
  }
}

// ---------- HTTP ----------
const MIME = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8', '.md': 'text/markdown; charset=utf-8',
  '.wasm': 'application/wasm', '.png': 'image/png', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.woff': 'font/woff',
  '.webmanifest': 'application/manifest+json', '.zip': 'application/zip', '.tar': 'application/x-tar', '.ts': 'text/plain; charset=utf-8',
  '.so': 'application/octet-stream', '.dat': 'application/octet-stream', '.data': 'application/octet-stream',
};
const CSP = [
  "default-src 'self'",
  "script-src 'self' 'unsafe-eval' 'wasm-unsafe-eval' blob:",
  "worker-src 'self' blob:",
  "connect-src 'self'",
  "img-src 'self' data: blob:",
  "style-src 'self' 'unsafe-inline'",
  "font-src 'self' data:",
  "frame-src 'self' blob: data:",
  "base-uri 'self'",
  "form-action 'none'",
].join('; ');

// L'anteprima HTML ha una CSP propria: script inline sì (sono quelli dell'utente), rete no.
const PREVIEW_CSP = "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; font-src data:; media-src data:; form-action 'none'";

function allowedOrigin(req) {
  const origin = req.headers.origin;
  if (!origin) return true;
  try {
    const u = new URL(origin);
    if (u.host === req.headers.host) return true;
    if (['localhost', '127.0.0.1', '[::1]'].includes(u.hostname)) return true;
  } catch {
    return false;
  }
  return false;
}

function send(res, status, body, headers = {}) {
  const data = typeof body === 'string' || Buffer.isBuffer(body) ? body : JSON.stringify(body);
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...headers });
  res.end(data);
}

async function readBody(req, limit = 300000) {
  let size = 0;
  const chunks = [];
  for await (const c of req) {
    size += c.length;
    if (size > limit) throw new Error('richiesta troppo grande');
    chunks.push(c);
  }
  return JSON.parse(Buffer.concat(chunks).toString('utf8') || '{}');
}

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x');
  if (url.pathname.startsWith('/api/')) {
    const cors = req.headers.origin && allowedOrigin(req) ? { 'Access-Control-Allow-Origin': req.headers.origin, 'Access-Control-Allow-Headers': 'Content-Type, X-PixelCode-Token', 'Vary': 'Origin' } : {};
    if (!allowedOrigin(req)) return send(res, 403, { error: 'origine non permessa' });
    if (req.method === 'OPTIONS') return send(res, 204, '', cors);
    if (TOKEN && req.headers['x-pixelcode-token'] !== TOKEN && req.socket.remoteAddress !== '127.0.0.1' && req.socket.remoteAddress !== '::1' && req.socket.remoteAddress !== '::ffff:127.0.0.1')
      return send(res, 401, { error: 'codice di abbinamento mancante o errato' }, cors);
    if (url.pathname === '/api/health') {
      if (url.searchParams.has('refresh')) detectAll();
      const languages = Object.fromEntries(Object.entries(toolchains).map(([k, v]) => [k, { available: v.available, version: v.version, install: v.install }]));
      return send(res, 200, { app: 'pixelcode-runner', version: 1, sandbox: sandbox ? sandbox.label : 'nessuna', languages }, cors);
    }
    if (url.pathname === '/api/run' && req.method === 'POST') {
      let body;
      try {
        body = await readBody(req);
      } catch (e) {
        return send(res, 400, { error: e.message }, cors);
      }
      if (typeof body.code !== 'string') return send(res, 400, { error: 'codice mancante' }, cors);
      const r = await enqueue(() => runCode(body));
      return send(res, r.status, r.body, cors);
    }
    return send(res, 404, { error: 'non trovato' }, cors);
  }
  // File statici dell'app
  if (!fs.existsSync(DIST)) return send(res, 200, '<h1>PixelCode</h1><p>Prima compila l\'app con <code>npm run build</code> (oppure usa <code>npm start</code>).</p>', { 'Content-Type': 'text/html; charset=utf-8' });
  let file = path.normalize(path.join(DIST, decodeURIComponent(url.pathname)));
  if (!file.startsWith(DIST)) return send(res, 403, 'no');
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  if (!fs.existsSync(file)) file = path.join(DIST, 'index.html');
  const ext = path.extname(file);
  const immutable = /\/(assets|runtimes)\//.test(file);
  res.writeHead(200, {
    'Content-Type': MIME[ext] || 'application/octet-stream',
    'Content-Length': fs.statSync(file).size,
    'Cache-Control': immutable ? 'public, max-age=604800' : 'no-cache',
    'Content-Security-Policy': path.basename(file) === 'preview.html' ? PREVIEW_CSP : CSP,
    'X-Content-Type-Options': 'nosniff',
    'Referrer-Policy': 'no-referrer',
  });
  if (req.method === 'HEAD') return res.end();
  fs.createReadStream(file).pipe(res);
});

server.listen(PORT, LAN ? '0.0.0.0' : '127.0.0.1', () => {
  const avail = Object.entries(toolchains).map(([k, v]) => `  ${v.available ? '✔' : '✘'} ${k.padEnd(7)} ${v.available ? v.version : '— ' + v.install}`).join('\n');
  console.log(`\n  ▶ PixelCode è pronto: http://127.0.0.1:${PORT}/`);
  if (LAN) {
    const ips = Object.values(os.networkInterfaces()).flat().filter((i) => i && i.family === 'IPv4' && !i.internal).map((i) => i.address);
    console.log(`  📱 Dal telefono (stessa Wi-Fi): ${ips.map((ip) => `http://${ip}:${PORT}/`).join('  ')}`);
    console.log(`  🔑 Codice di abbinamento: ${TOKEN}  (Impostazioni → Runner locale)`);
  }
  console.log(`  🛡  Sandbox: ${sandbox ? sandbox.label : 'NON DISPONIBILE: i linguaggi locali sono disattivati'}`);
  console.log(`\n  Toolchain per i linguaggi locali:\n${avail}\n`);
});
