// Verifica locale dei livelli JavaScript per scripts/course/build.py.
// Legge da stdin un JSON [{code, tests|null}, ...] e restituisce [{ok, out}, ...]: come nel gioco,
// il codice dell'utente e i test girano nello stesso ambito, con check/eq/OUTPUT.
import fs from 'node:fs';
import path from 'node:path';
import ts from 'typescript';
import { inspect } from '../../src/runtimes/workers/inspect.js';

const LIBDIR = path.dirname(ts.getDefaultLibFilePath({}));
const worker = fs.readFileSync(new URL('../../src/runtimes/workers/js.worker.js', import.meta.url), 'utf8');
const AMBIENT = worker.match(/const AMBIENT = `([\s\S]*?)`;/)[1];

/** Come compileTs del gioco: strict, solo lib ES2022. Restituisce il JS o null se ci sono errori di tipo. */
function compileTs(full) {
  const files = { '/main.ts': full, '/pixel.d.ts': AMBIENT };
  const options = { target: ts.ScriptTarget.ES2022, lib: ['lib.es2022.d.ts'], strict: true, noEmit: true, types: [], noImplicitAny: true };
  const host = ts.createCompilerHost(options);
  const read = (n) => files[n] ?? (fs.existsSync(path.join(LIBDIR, path.basename(n))) ? fs.readFileSync(path.join(LIBDIR, path.basename(n)), 'utf8') : undefined);
  host.getSourceFile = (n, l) => { const t = read(n); return t == null ? undefined : ts.createSourceFile(n, t, l); };
  host.fileExists = (n) => read(n) != null;
  host.readFile = read;
  host.getDefaultLibFileName = () => '/lib.es2022.d.ts';
  host.getCurrentDirectory = () => '/';
  const prog = ts.createProgram(['/main.ts', '/pixel.d.ts'], options, host);
  const errs = ts.getPreEmitDiagnostics(prog).filter((d) => d.category === ts.DiagnosticCategory.Error);
  if (errs.length) return { error: errs.map((d) => ts.flattenDiagnosticMessageText(d.messageText, ' ')).slice(0, 2).join(' | ') };
  return { js: ts.transpileModule(full, { compilerOptions: { target: ts.ScriptTarget.ES2022, module: ts.ModuleKind.None } }).outputText };
}

function deepEqual(a, b) {
  if (Object.is(a, b)) return true;
  if (typeof a === 'number' && typeof b === 'number') return Math.abs(a - b) <= 1e-9 * Math.max(1, Math.abs(a), Math.abs(b));
  if (typeof a !== typeof b || a === null || b === null || typeof a !== 'object') return false;
  if (Array.isArray(a) !== Array.isArray(b)) return false;
  if (a instanceof Map && b instanceof Map) return deepEqual([...a], [...b]);
  if (a instanceof Set && b instanceof Set) return deepEqual([...a], [...b]);
  const ka = Object.keys(a);
  const kb = Object.keys(b);
  return ka.length === kb.length && ka.every((k) => deepEqual(a[k], b[k]));
}

async function run({ code, tests, lang }) {
  const out = [];
  const results = [];
  let inTests = false;
  const write = (args) => { if (!inTests) out.push(args.map((a) => (typeof a === 'string' ? a : inspect(a))).join(' ')); };
  globalThis.console = { log: (...a) => write(a), info: (...a) => write(a), warn: (...a) => write(a), error: (...a) => write(a), table: (a) => write([a]) };
  globalThis.__pc_startTests = () => { inTests = true; globalThis.OUTPUT = out.join('\n') + (out.length ? '\n' : ''); };
  globalThis.check = (n, c) => results.push(!!c);
  globalThis.eq = (n, a, b) => results.push(deepEqual(a, b));
  let js = tests == null ? code : `${code}\n;__pc_startTests();\n${tests}`;
  let ok = true;
  if (lang === 'typescript') {
    const c = compileTs(tests == null ? `${code}\n` : `${code}\n__pc_startTests();\n${tests}\n`);
    if (c.error) return { ok: false, out: '', err: c.error };
    js = c.js;
  }
  try {
    await (0, eval)(`(async () => {\n${js}\n})()`);
    await new Promise((r) => setTimeout(r, 30));
  } catch {
    ok = false;
  }
  if (tests != null) ok = ok && results.length > 0 && results.every(Boolean);
  return { ok, out: out.join('\n') };
}

const realConsole = console;
let input = '';
for await (const c of process.stdin) input += c;
const res = [];
for (const job of JSON.parse(input)) res.push(await run(job));
realConsole.log(JSON.stringify(res));
