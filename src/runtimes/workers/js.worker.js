// JavaScript (e TypeScript compilato con il compilatore ufficiale) in un Web Worker isolato.
import { lockDownWorkerGlobals } from '../lockdown.js';
import { inspect } from './inspect.js';
import { parse as acornParse } from 'acorn';

let ts = null;
let libFiles = null;
let isTs = false;

const TS_LIBS = [
  'lib.es5.d.ts', 'lib.es2015.d.ts', 'lib.es2015.core.d.ts', 'lib.es2015.collection.d.ts',
  'lib.es2015.generator.d.ts', 'lib.es2015.iterable.d.ts', 'lib.es2015.promise.d.ts',
  'lib.es2015.proxy.d.ts', 'lib.es2015.reflect.d.ts', 'lib.es2015.symbol.d.ts',
  'lib.es2015.symbol.wellknown.d.ts', 'lib.es2016.d.ts', 'lib.es2016.array.include.d.ts',
  'lib.es2016.intl.d.ts', 'lib.es2017.d.ts', 'lib.es2017.object.d.ts', 'lib.es2017.string.d.ts',
  'lib.es2017.intl.d.ts', 'lib.es2017.typedarrays.d.ts', 'lib.es2017.sharedmemory.d.ts',
  'lib.es2017.date.d.ts', 'lib.es2017.arraybuffer.d.ts', 'lib.es2018.d.ts', 'lib.es2018.asynciterable.d.ts',
  'lib.es2018.asyncgenerator.d.ts', 'lib.es2018.promise.d.ts', 'lib.es2018.regexp.d.ts',
  'lib.es2018.intl.d.ts', 'lib.es2019.d.ts', 'lib.es2019.array.d.ts', 'lib.es2019.object.d.ts',
  'lib.es2019.string.d.ts', 'lib.es2019.symbol.d.ts', 'lib.es2019.intl.d.ts', 'lib.es2020.d.ts',
  'lib.es2020.bigint.d.ts', 'lib.es2020.date.d.ts', 'lib.es2020.number.d.ts', 'lib.es2020.promise.d.ts',
  'lib.es2020.sharedmemory.d.ts', 'lib.es2020.string.d.ts', 'lib.es2020.symbol.wellknown.d.ts',
  'lib.es2020.intl.d.ts', 'lib.es2021.d.ts', 'lib.es2021.promise.d.ts', 'lib.es2021.string.d.ts',
  'lib.es2021.weakref.d.ts', 'lib.es2021.intl.d.ts', 'lib.es2022.d.ts', 'lib.es2022.array.d.ts',
  'lib.es2022.error.d.ts', 'lib.es2022.intl.d.ts', 'lib.es2022.object.d.ts',
  'lib.es2022.regexp.d.ts', 'lib.es2022.string.d.ts', 'lib.decorators.d.ts', 'lib.decorators.legacy.d.ts',
];

const AMBIENT = `
declare const console: { log(...a: any[]): void; error(...a: any[]): void; warn(...a: any[]): void; info(...a: any[]): void; table(...a: any[]): void; };
declare function setTimeout(fn: (...a: any[]) => void, ms?: number, ...args: any[]): number;
declare function clearTimeout(id?: number): void;
declare function setInterval(fn: (...a: any[]) => void, ms?: number, ...args: any[]): number;
declare function clearInterval(id?: number): void;
declare function check(nome: string, cond: unknown, msg?: string): void;
declare function eq(nome: string, ottenuto: unknown, atteso: unknown): void;
declare function __pc_startTests(): void;
declare const OUTPUT: string;
`;

function deepEqual(a, b) {
  if (Object.is(a, b)) return true;
  // decimali con tolleranza (0.1 + 0.2 vale come 0.3)
  if (typeof a === 'number' && typeof b === 'number') return Math.abs(a - b) <= 1e-9 * Math.max(1, Math.abs(a), Math.abs(b));
  if (typeof a !== typeof b || a === null || b === null || typeof a !== 'object') return false;
  if (Array.isArray(a) !== Array.isArray(b)) return false;
  if (a instanceof Map && b instanceof Map) return deepEqual([...a], [...b]);
  if (a instanceof Set && b instanceof Set) return deepEqual([...a], [...b]);
  const ka = Object.keys(a);
  const kb = Object.keys(b);
  return ka.length === kb.length && ka.every((k) => deepEqual(a[k], b[k]));
}

// ---------- Source map minimale (solo righe) per TypeScript ----------
const B64 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
function decodeLines(mappings) {
  // restituisce: riga generata (0-based) -> riga sorgente (0-based)
  const map = [];
  let srcLine = 0;
  mappings.split(';').forEach((group, genLine) => {
    let best = null;
    for (const seg of group.split(',')) {
      if (!seg) continue;
      const vals = [];
      let shift = 0;
      let value = 0;
      for (const ch of seg) {
        let d = B64.indexOf(ch);
        const cont = d & 32;
        d &= 31;
        value += d << shift;
        if (cont) shift += 5;
        else {
          vals.push(value & 1 ? -(value >> 1) : value >> 1);
          value = 0;
          shift = 0;
        }
      }
      if (vals.length >= 4) {
        srcLine += vals[2];
        if (best === null) best = srcLine;
      }
    }
    map[genLine] = best;
  });
  return map;
}

function compileTs(code, tests, mode) {
  const userLines = code.split('\n').length;
  const full = mode === 'test' && tests ? `${code}\n__pc_startTests();\n${tests}\n` : `${code}\n`;
  const files = { 'main.ts': full, 'pixel.d.ts': AMBIENT, ...libFiles };
  const options = {
    target: ts.ScriptTarget.ES2022,
    lib: ['lib.es2022.d.ts'],
    strict: true,
    noEmit: true,
    types: [],
    noImplicitAny: true,
  };
  const host = {
    getSourceFile: (name, lang) => (files[name] != null ? ts.createSourceFile(name, files[name], lang) : undefined),
    getDefaultLibFileName: () => 'lib.es2022.d.ts',
    writeFile: () => {},
    getCurrentDirectory: () => '/',
    getDirectories: () => [],
    fileExists: (n) => files[n] != null,
    readFile: (n) => files[n],
    getCanonicalFileName: (n) => n,
    useCaseSensitiveFileNames: () => true,
    getNewLine: () => '\n',
  };
  const program = ts.createProgram(['main.ts', 'pixel.d.ts'], options, host);
  const diags = ts.getPreEmitDiagnostics(program).filter((d) => d.category === ts.DiagnosticCategory.Error);
  if (diags.length) {
    const first = diags[0];
    const msgs = diags.slice(0, 8).map((d) => {
      const text = ts.flattenDiagnosticMessageText(d.messageText, '\n');
      if (d.file && d.start != null) {
        const { line, character } = d.file.getLineAndCharacterOfPosition(d.start);
        const inTests = line + 1 > userLines;
        const where = inTests ? `test.ts:${line + 1 - userLines - 1}` : `main.ts:${line + 1}`;
        return { text: `${where}:${character + 1} - error TS${d.code}: ${text}`, line: inTests ? null : line + 1, code: d.code, inTests };
      }
      return { text: `error TS${d.code}: ${text}`, line: null, code: d.code };
    });
    const firstUser = msgs.find((m) => !m.inTests) || msgs[0];
    return {
      compileError: {
        type: 'TypeError TS' + first.code,
        message: firstUser.text.replace(/^[^ ]+ - /, ''),
        line: firstUser.line,
        text: msgs.map((m) => m.text).join('\n'),
        tsCode: firstUser.code,
        inTests: !!firstUser.inTests,
      },
    };
  }
  const out = ts.transpileModule(full, {
    compilerOptions: { target: ts.ScriptTarget.ES2022, module: ts.ModuleKind.None, sourceMap: true },
    fileName: 'main.ts',
  });
  const lineMap = decodeLines(JSON.parse(out.sourceMapText).mappings);
  const js = out.outputText.replace(/\/\/# sourceMappingURL=.*$/m, '');
  return { js, lineMap, userLines };
}

function makeRunner(source, { userLines, lineMap, testsEnabled }) {
  const out = [];
  let testOut = null;
  let inTests = false;
  const write = (args) => {
    const s = args.map((a) => (typeof a === 'string' ? a : inspect(a))).join(' ');
    (inTests ? testOut : out).push(s);
  };
  const fakeConsole = { log: (...a) => write(a), info: (...a) => write(a), warn: (...a) => write(a), error: (...a) => write(a), debug: (...a) => write(a), table: (a) => write([a]) };
  self.console = fakeConsole;
  const g = self;
  g.__pc_startTests = () => {
    if (!testsEnabled) return;
    inTests = true;
    testOut = [];
    g.OUTPUT = out.join('\n') + (out.length ? '\n' : '');
  };
  g.check = (nome, cond, msg = 'condizione falsa') => {
    const ok = !!cond;
    testOut.push(`##TEST|${ok ? 'OK' : 'FAIL'}|${nome}|${ok ? '' : String(msg).replace(/\n/g, '\\n').replace(/\|/g, '/')}`);
  };
  g.eq = (nome, got, want) => g.check(nome, deepEqual(got, want), `atteso ${inspect(want)}, ottenuto ${inspect(got)}`);
  const mapLine = (line) => {
    if (line == null) return null;
    if (lineMap) {
      const l = lineMap[line - 1];
      return l == null ? null : l + 1;
    }
    return line;
  };
  const describe = (err) => {
    const stack = String((err && err.stack) || '');
    const m = stack.match(/main\.js:(\d+):(\d+)/);
    let line = m ? mapLine(Number(m[1]) - 1) : null;
    const inTestsCode = line != null && userLines != null && line > userLines;
    const name = (err && err.name) || 'Error';
    const message = err && err.message != null ? String(err.message) : String(err);
    if (inTestsCode) line = null;
    return {
      type: name,
      message,
      line,
      inTests: inTestsCode || inTests,
      text: `${name}: ${message}${line ? `\n    alla riga ${line} di main` : ''}`,
    };
  };
  return { out, getTestOut: () => testOut, describe, isInTests: () => inTests };
}

async function runJs(payload) {
  const { code, tests, mode } = payload;
  const testsEnabled = mode === 'test' && !!tests;
  let js;
  let lineMap = null;
  const userLines = code.split('\n').length;
  if (isTs) {
    const c = compileTs(code, tests, mode);
    if (c.compileError) return { stdout: '', compileError: c.compileError };
    js = c.js;
    lineMap = c.lineMap;
  } else {
    js = testsEnabled ? `${code}\n;__pc_startTests();\n${tests}` : code;
  }
  const r = makeRunner(js, { userLines, lineMap, testsEnabled });
  const wrapped = `(async () => {\n${js}\n})()\n//# sourceURL=main.js`;
  // le righe del sorgente partono dalla 2 per via dell'involucro
  let error = null;
  let compileError = null;
  try {
    const p = (0, eval)(wrapped);
    await p;
    // lascia finire i timer brevi (setTimeout) del programma
    await new Promise((res) => setTimeout(res, 30));
  } catch (err) {
    const d = r.describe(err);
    if (err instanceof SyntaxError) {
      let line = d.line;
      try {
        acornParse(`(async () => {\n${js}\n})()`, { ecmaVersion: 'latest', locations: true });
      } catch (pe) {
        if (pe.loc) line = lineMap ? lineMap[pe.loc.line - 2] + 1 || null : pe.loc.line - 1;
      }
      const inT = line != null && line > userLines;
      compileError = { type: 'SyntaxError', message: err.message, line: inT ? null : line, inTests: inT, text: `SyntaxError: ${err.message}${line && !inT ? `\n    alla riga ${line}` : ''}` };
    } else error = d;
  }
  const testOut = r.getTestOut();
  const stdout = r.out.join('\n') + (r.out.length ? '\n' : '') + (testOut ? testOut.join('\n') : '');
  const res = { stdout };
  if (compileError) res.compileError = compileError;
  if (error) res.error = error;
  return res;
}

self.onmessage = async (e) => {
  const m = e.data;
  if (m.type === 'init') {
    try {
      isTs = !!(m.flags && m.flags.ts);
      if (isTs) {
        self.postMessage({ type: 'status', text: 'Carico il compilatore TypeScript…', progress: 0.1 });
        const mod = await import('typescript');
        ts = mod.default || mod;
        libFiles = {};
        await Promise.all(
          TS_LIBS.map(async (f) => {
            const r = await fetch(m.base + 'runtimes/ts/' + f);
            if (!r.ok) throw new Error(`manca ${f}`);
            libFiles[f] = await r.text();
          }),
        );
      }
      lockDownWorkerGlobals();
      self.postMessage({ type: 'ready', info: { ts: isTs ? ts.version : null } });
    } catch (err) {
      self.postMessage({ type: 'init-error', message: String(err && err.message || err) });
    }
    return;
  }
  if (m.type === 'run') {
    let result;
    try {
      result = await runJs(m.payload);
    } catch (err) {
      result = { stdout: '', error: { message: String(err && err.message || err) } };
    }
    self.postMessage({ type: 'result', id: m.id, result });
  }
};
