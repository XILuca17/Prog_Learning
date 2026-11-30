// C e C++ reali: Clang/LLVM compilato in WebAssembly produce un programma WASI,
// eseguito in un sotto-worker separato (terminabile) con memoria massima limitata.
let runClang = null;

const MAX_MEMORY = 128 * 1024 * 1024; // limite di memoria del programma (128 MB)

const C_PRELUDE = (hasMain) => `#include <stdio.h>
#include <string.h>
#include <math.h>
static void check(const char *nome, int cond, const char *msg) {
  printf("##TEST|%s|%s|%s\\n", cond ? "OK" : "FAIL", nome, cond ? "" : (msg ? msg : "condizione falsa"));
}
static void eq_int(const char *nome, long long ottenuto, long long atteso) {
  char b[160]; snprintf(b, sizeof b, "atteso %lld, ottenuto %lld", atteso, ottenuto); check(nome, ottenuto == atteso, b);
}
static void eq_double(const char *nome, double ottenuto, double atteso) {
  char b[160]; snprintf(b, sizeof b, "atteso %g, ottenuto %g", atteso, ottenuto); check(nome, fabs(ottenuto - atteso) < 1e-6, b);
}
static void eq_str(const char *nome, const char *ottenuto, const char *atteso) {
  char b[400]; snprintf(b, sizeof b, "atteso \\"%s\\", ottenuto \\"%s\\"", atteso, ottenuto ? ottenuto : "(NULL)");
  check(nome, ottenuto && strcmp(ottenuto, atteso) == 0, b);
}
${hasMain ? '#define main pc_user_main' : ''}
#include "main.c"
${hasMain ? '#undef main' : ''}
`;

const CPP_PRELUDE = (hasMain) => `#include <cstdio>
#include <cmath>
#include <string>
#include <vector>
#include <sstream>
#include <iostream>
template <typename T, typename = void> struct pc_printable : std::false_type {};
template <typename T> struct pc_printable<T, decltype(void(std::declval<std::ostream&>() << std::declval<const T&>()))> : std::true_type {};
template <typename T> std::string pc_repr(const T& v) {
  if constexpr (pc_printable<T>::value) { std::ostringstream o; o << v; return o.str(); }
  else return "?";
}
template <typename T> std::string pc_repr(const std::vector<T>& v) {
  std::string s = "{"; for (size_t i = 0; i < v.size(); i++) { if (i) s += ", "; s += pc_repr(v[i]); } return s + "}";
}
inline void check(const std::string& nome, bool cond, const std::string& msg = "condizione falsa") {
  std::cout << std::flush; std::printf("##TEST|%s|%s|%s\\n", cond ? "OK" : "FAIL", nome.c_str(), cond ? "" : msg.c_str()); std::fflush(stdout);
}
template <typename A, typename B> void eq(const std::string& nome, const A& ottenuto, const B& atteso) {
  check(nome, ottenuto == atteso, "atteso " + pc_repr(atteso) + ", ottenuto " + pc_repr(ottenuto));
}
inline void eq(const std::string& nome, double ottenuto, double atteso) {
  check(nome, std::fabs(ottenuto - atteso) < 1e-6, "atteso " + pc_repr(atteso) + ", ottenuto " + pc_repr(ottenuto));
}
${hasMain ? '#define main pc_user_main' : ''}
#include "main.cpp"
${hasMain ? '#undef main' : ''}
`;

function assemble(lang, code, tests, mode) {
  const main = lang === 'cpp' ? 'main.cpp' : 'main.c';
  const files = { [main]: code };
  if (mode !== 'test' || !tests) return { files, entry: main };
  const hasMain = /\bint\s+main\s*\(/.test(code);
  const prelude = lang === 'cpp' ? CPP_PRELUDE(hasMain) : C_PRELUDE(hasMain);
  const flush = lang === 'cpp' ? 'std::cout << std::flush; std::fflush(stdout);' : 'fflush(stdout);';
  const t = lang === 'cpp' ? 'test.cpp' : 'test.c';
  files[t] = `${prelude}
int main(void) {
${hasMain ? `  pc_user_main(); ${flush} printf("\\n");` : ''}
${tests}
  ${flush}
  return 0;
}
`;
  return { files, entry: t };
}

function decoder() {
  const parts = [];
  const td = new TextDecoder();
  return { push: (b) => b && parts.push(td.decode(b, { stream: true })), text: () => parts.join('') + td.decode() };
}

async function runWasm(bytes, stdin, timeout) {
  const mod = await WebAssembly.compile(bytes);
  return new Promise((resolve) => {
    const w = new Worker(new URL('./wasi-run.worker.js', import.meta.url), { type: 'module' });
    const timer = setTimeout(() => {
      w.terminate();
      resolve({ timedOut: true, stdout: '', stderr: '' });
    }, timeout);
    w.onmessage = (e) => {
      clearTimeout(timer);
      w.terminate();
      resolve(e.data);
    };
    w.onerror = (e) => {
      clearTimeout(timer);
      w.terminate();
      resolve({ stdout: '', stderr: '', error: { message: e.message || 'errore' } });
    };
    w.postMessage({ module: mod, stdin: stdin || '' });
  });
}

function parseDiagnostics(text, mainFile, userLines) {
  const re = new RegExp(`(?:^|\\n)(?:\\.\\/)?(${mainFile.replace('.', '\\.')}|test\\.cp?p?|test\\.c):(\\d+):(\\d+): (?:fatal )?error: (.*)`);
  const m = text.match(re);
  if (m) {
    const inTests = m[1] !== mainFile;
    return { type: 'compile', message: m[4], line: inTests ? null : Number(m[2]), inTests };
  }
  const ld = text.match(/wasm-ld: error: .*?: (undefined symbol: \w+)/);
  if (ld) return { type: 'link', message: ld[1], line: null };
  return { type: 'compile', message: text.split('\n').find((l) => /error/.test(l)) || 'errore di compilazione', line: null };
}

self.onmessage = async (e) => {
  const m = e.data;
  if (m.type === 'init') {
    try {
      self.postMessage({ type: 'status', text: 'Carico il compilatore C/C++ (≈100 MB, solo la prima volta)…', progress: 0.05 });
      const mod = await import(/* @vite-ignore */ m.base + 'runtimes/clang/bundle.js');
      runClang = mod.commands?.clang ? (args, files, opts) => mod.commands[args[0]](args.slice(1), files, opts) : mod.runClang;
      // Prima compilazione di prova: scarica e prepara tutto.
      await runClang(['clang', '-c', 'p.c', '-o', 'p.o'], { 'p.c': 'int x;' }, {
        stdout: null,
        stderr: null,
        fetchProgress: ({ totalLength, doneLength }) => self.postMessage({ type: 'status', text: 'Scarico il compilatore C/C++…', progress: totalLength ? doneLength / totalLength : 0 }),
      });
      self.postMessage({ type: 'ready', info: {} });
    } catch (err) {
      self.postMessage({ type: 'init-error', message: String(err && err.message || err) });
    }
    return;
  }
  if (m.type !== 'run') return;
  const { code, tests, mode, lang, stdin, runTimeout } = m.payload;
  const { files, entry } = assemble(lang, code, tests, mode);
  const mainFile = lang === 'cpp' ? 'main.cpp' : 'main.c';
  const cc = lang === 'cpp' ? 'clang++' : 'clang';
  const flags = lang === 'cpp' ? ['-std=c++20', '-fno-exceptions'] : ['-std=c17'];
  const errOut = decoder();
  let result;
  try {
    let out;
    try {
      out = await runClang(
        [cc, ...flags, '-O1', '-Wall', '-Wno-unused-function', '-Wno-unused-variable', '-fno-color-diagnostics',
          entry, '-o', 'prog.wasm', '-Wl,-z,stack-size=1048576', '-Wl,--max-memory=' + MAX_MEMORY],
        files,
        { stdout: null, stderr: errOut.push },
      );
    } catch (err) {
      const text = errOut.text();
      const d = parseDiagnostics(text, mainFile, code.split('\n').length);
      result = { stdout: '', compileError: { ...d, text: text.trim() || String(err.message) } };
      self.postMessage({ type: 'result', id: m.id, result });
      return;
    }
    const warnings = errOut.text();
    const r = await runWasm(out['prog.wasm'], stdin, runTimeout || 5000);
    result = { stdout: r.stdout || '', stderr: (warnings ? warnings + '\n' : '') + (r.stderr || ''), exitCode: r.exitCode ?? 0, timedOut: r.timedOut };
    if (r.error) result.error = r.error;
  } catch (err) {
    result = { stdout: '', error: { message: String(err && err.message || err) } };
  }
  self.postMessage({ type: 'result', id: m.id, result });
};
