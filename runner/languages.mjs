// Linguaggi eseguiti dal runner locale: rilevamento della toolchain,
// preparazione dei file (codice + test) e comandi di compilazione/esecuzione.
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const isMac = process.platform === 'darwin';

function which(bin, { real = true } = {}) {
  const r = spawnSync(isMac ? '/usr/bin/which' : 'which', [bin], { encoding: 'utf8', env: cleanEnv() });
  const p = r.status === 0 ? r.stdout.trim().split('\n')[0] : '';
  return p ? (real ? fs.realpathSync(p) : p) : '';
}

function version(bin, args, re = /(\d+\.\d+(\.\d+)?)/) {
  const r = spawnSync(bin, args, { encoding: 'utf8', timeout: 20000, env: cleanEnv() });
  const out = `${r.stdout || ''}\n${r.stderr || ''}`;
  const m = out.match(re);
  return r.status === 0 || m ? (m ? m[1] : 'ok') : '';
}

/** Ambiente minimo per i processi figli (niente variabili personali o proxy). */
export function cleanEnv(extra = {}) {
  const PATH = [
    '/opt/homebrew/bin', '/opt/homebrew/opt/openjdk/bin', '/usr/local/bin', '/usr/bin', '/bin', '/usr/sbin', '/sbin',
    path.join(process.env.HOME || '', '.cargo/bin'), path.join(process.env.HOME || '', '.dotnet'), '/usr/local/share/dotnet',
    path.join(process.env.HOME || '', '.sdkman/candidates/kotlin/current/bin'), path.join(process.env.HOME || '', '.sdkman/candidates/java/current/bin'),
  ].join(':');
  const loc = isMac ? 'en_US.UTF-8' : 'C.UTF-8';
  return { PATH, LANG: loc, LC_ALL: loc, ...(process.env.JAVA_HOME ? { JAVA_HOME: process.env.JAVA_HOME } : {}), ...extra };
}

// ---------- Prelude dei test per linguaggio ----------

const JAVA_TESTS = (tests, mainClass) => `import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.io.*;

public class PixelTests {
    static String OUTPUT = "";
    static void check(String nome, boolean cond) { check(nome, cond, "condizione falsa"); }
    static void check(String nome, boolean cond, String msg) {
        System.out.println("##TEST|" + (cond ? "OK" : "FAIL") + "|" + nome + "|" + (cond ? "" : msg.replace("\\n", "\\\\n").replace("|", "/")));
    }
    static void eq(String nome, Object ottenuto, Object atteso) {
        boolean ok;
        if (ottenuto instanceof Number && atteso instanceof Number && (ottenuto instanceof Double || atteso instanceof Double || ottenuto instanceof Float || atteso instanceof Float))
            ok = Math.abs(((Number) ottenuto).doubleValue() - ((Number) atteso).doubleValue()) < 1e-9;
        else if (ottenuto instanceof int[] && atteso instanceof int[]) ok = Arrays.equals((int[]) ottenuto, (int[]) atteso);
        else ok = Objects.equals(ottenuto, atteso);
        check(nome, ok, "atteso " + repr(atteso) + ", ottenuto " + repr(ottenuto));
    }
    static String repr(Object o) {
        if (o instanceof String) return "\\"" + o + "\\"";
        if (o instanceof int[]) return Arrays.toString((int[]) o);
        return String.valueOf(o);
    }
    public static void main(String[] args) throws Exception {
${mainClass ? `        PrintStream real = System.out;
        ByteArrayOutputStream buf = new ByteArrayOutputStream();
        System.setOut(new PrintStream(buf, true, "UTF-8"));
        try { ${mainClass}.main(new String[0]); } finally { System.out.flush(); System.setOut(real); }
        OUTPUT = buf.toString("UTF-8");
        System.out.print(OUTPUT);
        if (!OUTPUT.isEmpty() && !OUTPUT.endsWith("\\n")) System.out.println();` : ''}
        pixelTests();
    }
    static void pixelTests() throws Exception {
${tests}
    }
}
`;

const CS_TESTS = (tests, mainClass) => `using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;

public static class PixelTests {
    static string OUTPUT = "";
    static void check(string nome, bool cond, string msg = "condizione falsa") {
        Console.WriteLine("##TEST|" + (cond ? "OK" : "FAIL") + "|" + nome + "|" + (cond ? "" : msg.Replace("\\n", "\\\\n").Replace("|", "/")));
    }
    static string Repr(object o) {
        if (o == null) return "null";
        if (o is string s) return "\\"" + s + "\\"";
        if (o is IEnumerable e) return "[" + string.Join(", ", e.Cast<object>().Select(Repr)) + "]";
        return Convert.ToString(o, System.Globalization.CultureInfo.InvariantCulture);
    }
    static bool Same(object a, object b) {
        if (a is double || b is double) return Math.Abs(Convert.ToDouble(a) - Convert.ToDouble(b)) < 1e-9;
        if (a is string || b is string) return Equals(a, b);
        if (a is IEnumerable ea && b is IEnumerable eb) return ea.Cast<object>().SequenceEqual(eb.Cast<object>());
        return Equals(a, b);
    }
    static void eq(string nome, object ottenuto, object atteso) {
        check(nome, Same(ottenuto, atteso), "atteso " + Repr(atteso) + ", ottenuto " + Repr(ottenuto));
    }
    public static void Main() {
${mainClass ? `        var real = Console.Out;
        var buf = new StringWriter();
        Console.SetOut(buf);
        try { ${mainClass}; } finally { Console.SetOut(real); }
        OUTPUT = buf.ToString();
        Console.Write(OUTPUT);
        if (OUTPUT.Length > 0 && !OUTPUT.EndsWith("\\n")) Console.WriteLine();` : ''}
${tests}
    }
}
`;

const KOTLIN_TESTS = (tests, hasMain) => `var OUTPUT: String = ""

fun check(nome: String, cond: Boolean, msg: String = "condizione falsa") {
    println("##TEST|" + (if (cond) "OK" else "FAIL") + "|" + nome + "|" + (if (cond) "" else msg.replace("\\n", "\\\\n").replace("|", "/")))
}

fun eq(nome: String, ottenuto: Any?, atteso: Any?) {
    val ok = if (ottenuto is Double || atteso is Double) Math.abs((ottenuto as Number).toDouble() - (atteso as Number).toDouble()) < 1e-9 else ottenuto == atteso
    check(nome, ok, "atteso " + atteso + ", ottenuto " + ottenuto)
}

fun main(args: Array<String>) {
${hasMain ? `    val real = System.out
    val buf = java.io.ByteArrayOutputStream()
    System.setOut(java.io.PrintStream(buf, true, "UTF-8"))
    try { main() } finally { System.out.flush(); System.setOut(real) }
    OUTPUT = buf.toString("UTF-8")
    print(OUTPUT)
    if (OUTPUT.isNotEmpty() && !OUTPUT.endsWith("\\n")) println()` : ''}
${tests}
}
`;

const SWIFT_HELPERS = `func check(_ nome: String, _ cond: Bool, _ msg: String = "condizione falsa") {
    var m = ""
    for c in msg { if c == "\\n" { m += "\\\\n" } else if c == "|" { m += "/" } else { m.append(c) } }
    print("##TEST|\\(cond ? "OK" : "FAIL")|\\(nome)|\\(cond ? "" : m)")
}
func eq<T: Equatable>(_ nome: String, _ ottenuto: T, _ atteso: T) {
    check(nome, ottenuto == atteso, "atteso \\(atteso), ottenuto \\(ottenuto)")
}
func eq(_ nome: String, _ ottenuto: Double, _ atteso: Double) {
    check(nome, abs(ottenuto - atteso) < 1e-9, "atteso \\(atteso), ottenuto \\(ottenuto)")
}
`;

const RUST_TESTS = (tests, hasMain) => `
#[allow(dead_code)]
fn check(nome: &str, cond: bool, msg: &str) {
    let m = msg.replace('\\n', "\\\\n").replace('|', "/");
    println!("##TEST|{}|{}|{}", if cond { "OK" } else { "FAIL" }, nome, if cond { "" } else { &m });
}
#[allow(dead_code)]
fn eq<T: PartialEq + std::fmt::Debug>(nome: &str, ottenuto: T, atteso: T) {
    let msg = format!("atteso {:?}, ottenuto {:?}", atteso, ottenuto);
    check(nome, ottenuto == atteso, &msg);
}
fn main() {
${hasMain ? '    pc_user_main();\n    println!();' : ''}
${tests}
}
`;

const BASH_RUNNER = `check() {
  local nome="$1"; shift
  if "$@"; then echo "##TEST|OK|$nome|"; else echo "##TEST|FAIL|$nome|condizione falsa"; fi
}
eq() {
  if [ "$2" = "$3" ]; then echo "##TEST|OK|$1|"; else echo "##TEST|FAIL|$1|atteso '$3', ottenuto '$2'"; fi
}
source ./main.sh > ./.pc_out
__pc_status=$?
OUTPUT="$(cat ./.pc_out)"
cat ./.pc_out
[ -n "$OUTPUT" ] && echo
source ./tests.sh
`;

// ---------- Definizioni ----------

function dotnetInfo() {
  const dotnet = which('dotnet') || (fs.existsSync('/usr/local/share/dotnet/dotnet') ? '/usr/local/share/dotnet/dotnet' : '');
  if (!dotnet) return null;
  const sdks = spawnSync(dotnet, ['--list-sdks'], { encoding: 'utf8', env: cleanEnv({ DOTNET_CLI_TELEMETRY_OPTOUT: '1', DOTNET_NOLOGO: '1' }) }).stdout || '';
  const m = [...sdks.matchAll(/^(\d+)\.(\d+)\.(\d+)\s+\[(.+)\]/gm)].pop();
  if (!m) return null;
  const sdkVer = `${m[1]}.${m[2]}.${m[3]}`;
  const root = path.dirname(m[4]);
  const csc = path.join(m[4], sdkVer, 'Roslyn', 'bincore', 'csc.dll');
  const refBase = path.join(root, 'packs', 'Microsoft.NETCore.App.Ref');
  const refVer = fs.existsSync(refBase) ? fs.readdirSync(refBase).filter((v) => v.startsWith(m[1] + '.')).sort().pop() : null;
  if (!refVer || !fs.existsSync(csc)) return null;
  const tfm = `net${m[1]}.0`;
  const refDir = path.join(refBase, refVer, 'ref', tfm);
  return { dotnet, csc, refDir, tfm, major: m[1], version: sdkVer, root: fs.realpathSync(root) };
}

let dotnetCache;

export const LANGUAGES = {
  java: {
    install: 'Installa un JDK 17+ (gratis): "brew install openjdk" oppure Temurin da adoptium.net.',
    detect() {
      const javac = which('javac');
      const java = which('java');
      if (!javac || !java) return null;
      const v = version(javac, ['-version'], /javac (\d+[\w.]*)/);
      return v ? { version: `JDK ${v}`, readDirs: [path.dirname(path.dirname(java))] } : null;
    },
    prepare({ code, tests, mode }) {
      const pub = code.match(/public\s+(?:final\s+)?class\s+(\w+)/);
      const file = (pub ? pub[1] : 'Main') + '.java';
      const mainClass = (code.match(/class\s+(\w+)[^{]*\{[\s\S]*?static\s+void\s+main\s*\(/) || [])[1];
      const files = { [file]: code };
      const testMode = mode === 'test' && tests;
      if (testMode) files['PixelTests.java'] = JAVA_TESTS(tests, mainClass);
      const runClass = testMode ? 'PixelTests' : mainClass;
      if (!runClass) return { error: 'Manca il metodo main: scrivi "public static void main(String[] args)" in una classe.' };
      return {
        files,
        userFile: file,
        steps: [
          { phase: 'compile', cmd: 'javac', args: ['-encoding', 'UTF-8', '-Xlint:none', '-d', 'out', ...Object.keys(files)] },
          { phase: 'run', cmd: 'java', args: ['-Xmx256m', '-Xss8m', '-XX:+UseSerialGC', '-XX:TieredStopAtLevel=1', '-Dfile.encoding=UTF-8', '-Dstdout.encoding=UTF-8', '-cp', 'out', runClass] },
        ],
      };
    },
    errorLine: (text, userFile) => {
      const m = text.match(new RegExp(`${userFile.replace('.', '\\.')}:(\\d+): error: (.*)`));
      return m ? { line: Number(m[1]), message: m[2] } : null;
    },
    runtimeLine: (text, userFile) => {
      const m = text.match(new RegExp(`\\(${userFile.replace('.', '\\.')}:(\\d+)\\)`));
      return m ? Number(m[1]) : null;
    },
  },

  csharp: {
    install: 'Installa il .NET SDK (gratis): "brew install --cask dotnet-sdk" oppure da dotnet.microsoft.com.',
    detect() {
      dotnetCache = dotnetInfo();
      return dotnetCache ? { version: `.NET ${dotnetCache.version}`, readDirs: [dotnetCache.root] } : null;
    },
    prepare({ code, tests, mode }, work) {
      const d = dotnetCache || (dotnetCache = dotnetInfo());
      const refs = fs.readdirSync(d.refDir).filter((f) => f.endsWith('.dll')).map((f) => `-r:${path.join(d.refDir, f)}`);
      const testMode = mode === 'test' && tests;
      const files = {
        'Program.cs': code,
        'Usings.cs': 'global using System;\nglobal using System.Collections.Generic;\nglobal using System.Linq;\nglobal using System.Text;\n',
      };
      const hasTopLevel = !/\bclass\b|\bstruct\b|\brecord\b|\binterface\b|\benum\b/.test(code.replace(/\/\/.*$/gm, '')) || /^\s*Console\./m.test(code);
      const mainType = (code.match(/(?:class|struct)\s+(\w+)[^{]*\{[\s\S]*?static\s+(?:void|int|async\s+Task)\s+Main\s*\(/) || [])[1];
      let mainCall = null;
      if (testMode && mainType) mainCall = `${mainType}.Main(${/Main\s*\(\s*string\[\]/.test(code) ? 'new string[0]' : ''})`;
      if (testMode) files['Tests.cs'] = CS_TESTS(tests, mainCall);
      fs.writeFileSync(path.join(work, 'refs.rsp'), refs.join('\n'));
      fs.writeFileSync(path.join(work, 'prog.runtimeconfig.json'), JSON.stringify({ runtimeOptions: { tfm: d.tfm, framework: { name: 'Microsoft.NETCore.App', version: `${d.major}.0.0` }, rollForward: 'LatestMinor' } }));
      const args = [d.csc, '-nologo', '-langversion:latest', '-nullable:disable', '-warn:0', '-target:exe', '-out:prog.dll', '@refs.rsp'];
      if (testMode) args.push('-main:PixelTests');
      if (testMode && hasTopLevel && !mainType) return { error: 'Per questo esercizio scrivi il codice dentro una classe (niente istruzioni "sciolte" fuori dalle classi).' };
      return {
        files,
        userFile: 'Program.cs',
        steps: [
          { phase: 'compile', cmd: d.dotnet, args: [...args, ...Object.keys(files)] },
          { phase: 'run', cmd: d.dotnet, args: ['prog.dll'] },
        ],
        env: { DOTNET_CLI_TELEMETRY_OPTOUT: '1', DOTNET_NOLOGO: '1', DOTNET_EnableDiagnostics: '0', DOTNET_gcServer: '0', DOTNET_TieredPGO: '0' },
      };
    },
    errorLine: (text) => {
      const m = text.match(/Program\.cs\((\d+),(\d+)\): error (CS\d+): (.*)/);
      return m ? { line: Number(m[1]), message: `${m[3]}: ${m[4]}` } : null;
    },
    runtimeLine: () => null,
  },

  kotlin: {
    install: 'Installa Kotlin (gratis): "brew install kotlin" (serve anche un JDK: "brew install openjdk").',
    detect() {
      const k = which('kotlinc');
      if (!k || !which('java')) return null;
      const v = version(k, ['-version'], /kotlinc-jvm (\d+\.\d+\.\d+)/);
      return v ? { version: `Kotlin ${v}`, readDirs: [path.dirname(path.dirname(k))] } : null;
    },
    prepare({ code, tests, mode }) {
      const testMode = mode === 'test' && tests;
      const hasMain = /fun\s+main\s*\(\s*\)/.test(code);
      const files = { 'Main.kt': code };
      if (testMode) files['PixelTests.kt'] = KOTLIN_TESTS(tests, hasMain);
      if (!testMode && !/fun\s+main\s*\(/.test(code)) return { error: 'Manca la funzione main: scrivi "fun main() { ... }".' };
      return {
        files,
        userFile: 'Main.kt',
        steps: [
          { phase: 'compile', cmd: 'kotlinc', args: [...Object.keys(files), '-nowarn', '-d', 'out'], timeoutMs: 90000 },
          { phase: 'run', cmd: 'java', args: ['-Xmx256m', '-XX:+UseSerialGC', '-XX:TieredStopAtLevel=1', '-Dfile.encoding=UTF-8', '-Dstdout.encoding=UTF-8', '-cp', `out${path.delimiter}${'__KOTLIN_STDLIB__'}`, testMode ? 'PixelTestsKt' : 'MainKt'] },
        ],
      };
    },
    errorLine: (text) => {
      const m = text.match(/Main\.kt:(\d+):(\d+): error: (.*)/);
      return m ? { line: Number(m[1]), message: m[3] } : null;
    },
    runtimeLine: (text) => {
      const m = text.match(/\(Main\.kt:(\d+)\)/);
      return m ? Number(m[1]) : null;
    },
  },

  swift: {
    install: 'Installa gli strumenti di Xcode (gratis): "xcode-select --install".',
    detect() {
      const s = which('swiftc', { real: false });
      if (!s) return null;
      const v = version(s, ['--version'], /Swift version (\d+\.\d+(\.\d+)?)/);
      // su Linux la toolchain può stare fuori da /usr: la sandbox deve poterla leggere
      return v ? { version: `Swift ${v}`, readDirs: [path.dirname(path.dirname(fs.realpathSync(s)))] } : null;
    },
    prepare({ code, tests, mode }) {
      const testMode = mode === 'test' && tests;
      const files = { 'main.swift': testMode ? `${code}\nprint("")\n${tests}\n` : code };
      if (testMode) files['PixelHelpers.swift'] = SWIFT_HELPERS;
      return {
        files,
        userFile: 'main.swift',
        userLines: code.split('\n').length,
        steps: [
          { phase: 'compile', cmd: 'swiftc', args: ['-Onone', '-module-cache-path', 'mc', '-o', 'prog', ...Object.keys(files)], timeoutMs: 90000 },
          { phase: 'run', cmd: './prog', args: [] },
        ],
        env: { CLANG_MODULE_CACHE_PATH: 'mc' },
      };
    },
    errorLine: (text) => {
      const m = text.match(/main\.swift:(\d+):(\d+): error: (.*)/);
      return m ? { line: Number(m[1]), message: m[3] } : null;
    },
    runtimeLine: (text) => {
      const m = text.match(/main\.swift:(\d+)/);
      return m ? Number(m[1]) : null;
    },
  },

  rust: {
    install: 'Installa Rust (gratis): "curl https://sh.rustup.rs -sSf | sh" oppure "brew install rust".',
    detect() {
      const r = which('rustc', { real: false });
      if (!r) return null;
      const sys = spawnSync(r, ['--print', 'sysroot'], { encoding: 'utf8', env: { ...cleanEnv(), HOME: process.env.HOME || '' } });
      const sysroot = (sys.stdout || '').trim();
      const real = sysroot && fs.existsSync(path.join(sysroot, 'bin', 'rustc')) ? path.join(sysroot, 'bin', 'rustc') : r;
      const v = version(real, ['--version'], /rustc (\d+\.\d+\.\d+)/);
      this.bin = real;
      return v ? { version: `rustc ${v}`, readDirs: sysroot ? [sysroot] : [] } : null;
    },
    prepare({ code, tests, mode }) {
      const testMode = mode === 'test' && tests;
      let src = code;
      if (testMode) {
        const hasMain = /^\s*fn\s+main\s*\(\s*\)/m.test(code);
        src = code.replace(/^(\s*)fn\s+main\s*\(\s*\)/m, '$1fn pc_user_main()') + RUST_TESTS(tests, hasMain);
      }
      return {
        files: { 'main.rs': src },
        userFile: 'main.rs',
        userLines: code.split('\n').length,
        steps: [
          { phase: 'compile', cmd: this.bin || 'rustc', args: ['--edition', '2021', '-C', 'debuginfo=0', '-A', 'dead_code', '-A', 'unused_variables', '-A', 'unused_mut', '-o', 'prog', 'main.rs'], timeoutMs: 60000 },
          { phase: 'run', cmd: './prog', args: [] },
        ],
      };
    },
    errorLine: (text) => {
      const m = text.match(/error(?:\[(E\d+)\])?: (.*)\n\s*--> main\.rs:(\d+):(\d+)/);
      return m ? { line: Number(m[3]), message: m[2] } : null;
    },
    runtimeLine: (text) => {
      const m = text.match(/main\.rs:(\d+):\d+/);
      return m ? Number(m[1]) : null;
    },
  },

  bash: {
    install: 'Bash è già presente su macOS (versione 3.2). Facoltativo: "brew install bash" per la versione 5.',
    detect() {
      const b = which('bash');
      if (!b) return null;
      const v = version(b, ['--version'], /version (\d+\.\d+(\.\d+)?)/);
      return v ? { version: `bash ${v}`, readDirs: [] } : null;
    },
    prepare({ code, tests, mode }) {
      const testMode = mode === 'test' && tests;
      const files = { 'main.sh': code };
      if (testMode) {
        files['tests.sh'] = tests;
        files['pc_run.sh'] = BASH_RUNNER;
      }
      return {
        files,
        userFile: 'main.sh',
        steps: [{ phase: 'run', cmd: 'bash', args: [testMode ? 'pc_run.sh' : 'main.sh'], timeoutMs: 10000 }],
      };
    },
    errorLine: (text) => {
      const m = text.match(/main\.sh: (?:line|riga) (\d+): (.*)/);
      return m ? { line: Number(m[1]), message: m[2] } : null;
    },
    runtimeLine: (text) => {
      const m = text.match(/main\.sh: (?:line|riga) (\d+)/);
      return m ? Number(m[1]) : null;
    },
  },
};

/** Per Kotlin: trova il jar della libreria standard accanto a kotlinc. */
export function kotlinStdlib() {
  const k = which('kotlinc');
  if (!k) return '';
  const home = path.dirname(path.dirname(k));
  for (const c of [path.join(home, 'lib', 'kotlin-stdlib.jar'), path.join(home, 'libexec', 'lib', 'kotlin-stdlib.jar')]) if (fs.existsSync(c)) return c;
  return '';
}
