// Registro dei runtime. Per aggiungere un linguaggio:
//  1. crea content/<id>/world.json con "runtime": "<nome>"
//  2. se il runtime non esiste, aggiungilo qui (browser: un worker; locale: runner/languages.mjs)
import { WorkerRuntime } from './worker-host.js';
import { runLocal, localStatus } from './local.js';
import { runHtml } from './html.js';
import { runtimeLoadMessage } from '../engine/net-errors.js';

const make = {
  python: () => new Worker(new URL('./workers/python.worker.js', import.meta.url), { type: 'module' }),
  javascript: () => new Worker(new URL('./workers/js.worker.js', import.meta.url), { type: 'module' }),
  sql: () => new Worker(new URL('./workers/sql.worker.js', import.meta.url), { type: 'module' }),
  php: () => new Worker(new URL('./workers/php.worker.js', import.meta.url), { type: 'module' }),
  ruby: () => new Worker(new URL('./workers/ruby.worker.js', import.meta.url), { type: 'module' }),
  go: () => new Worker(new URL('./workers/go.worker.js', import.meta.url), { type: 'module' }),
  clang: () => new Worker(new URL('./workers/clang.worker.js', import.meta.url), { type: 'module' }),
};

/**
 * Descrizione di ogni runtime.
 *  where: 'browser' | 'local' | 'iframe'
 *  phone: true se funziona anche sul telefono senza Mac
 */
export const RUNTIMES = {
  python: { where: 'browser', worker: 'python', label: 'Pyodide (CPython 3 in WebAssembly)', timeout: 8000, phone: true, size: '12 MB' },
  javascript: { where: 'browser', worker: 'javascript', label: 'JavaScript nel Web Worker', timeout: 5000, phone: true, size: '—' },
  typescript: { where: 'browser', worker: 'javascript', label: 'Compilatore TypeScript + Web Worker', timeout: 20000, phone: true, size: '9 MB', flags: { ts: true } },
  htmlcss: { where: 'iframe', label: 'Anteprima isolata (iframe sandbox)', timeout: 4000, phone: true, size: '—' },
  sql: { where: 'browser', worker: 'sql', label: 'SQLite in WebAssembly (sql.js)', timeout: 5000, phone: true, size: '1 MB' },
  php: { where: 'browser', worker: 'php', label: 'PHP 8.3 in WebAssembly', timeout: 15000, phone: true, size: '20 MB' },
  ruby: { where: 'browser', worker: 'ruby', label: 'CRuby 3.4 in WebAssembly', timeout: 15000, phone: true, size: '30 MB' },
  go: { where: 'browser', worker: 'go', label: 'Interprete Go (yaegi) in WebAssembly', timeout: 15000, phone: true, size: '40 MB' },
  c: { where: 'browser', worker: 'clang', instance: 'clang', label: 'Clang/LLVM in WebAssembly', timeout: 60000, runTimeout: 5000, phone: 'heavy', size: '100 MB', flags: { lang: 'c' } },
  cpp: { where: 'browser', worker: 'clang', instance: 'clang', label: 'Clang++/LLVM in WebAssembly', timeout: 60000, runTimeout: 5000, phone: 'heavy', size: '100 MB', flags: { lang: 'cpp' } },
  java: { where: 'local', label: 'JDK sul Mac (runner locale)', timeout: 30000, phone: false },
  csharp: { where: 'local', label: '.NET SDK sul Mac (runner locale)', timeout: 30000, phone: false },
  kotlin: { where: 'local', label: 'kotlinc sul Mac (runner locale)', timeout: 60000, phone: false },
  swift: { where: 'local', label: 'swiftc sul Mac (runner locale)', timeout: 60000, phone: false },
  rust: { where: 'local', label: 'rustc sul Mac (runner locale)', timeout: 60000, phone: false },
  bash: { where: 'local', label: 'bash sul Mac (runner locale)', timeout: 15000, phone: false },
};

const instances = {};

function workerFor(id) {
  const rt = RUNTIMES[id];
  const key = rt.instance || id; // C e C++ condividono lo stesso Clang
  if (!instances[key]) instances[key] = new WorkerRuntime(make[rt.worker], { name: key, initData: { flags: rt.flags || {} } });
  return instances[key];
}

export function runtimeInfo(id) {
  return RUNTIMES[id];
}

/** Precarica un runtime (per l'uso offline o per ridurre l'attesa). */
export async function warmUp(id, onStatus) {
  const rt = RUNTIMES[id];
  if (!rt) throw new Error(`Runtime sconosciuto: ${id}`);
  if (rt.where === 'browser') {
    const w = workerFor(id);
    if (onStatus) w.onStatus = onStatus;
    try {
      return await w.ensure();
    } catch (e) {
      throw new Error(runtimeLoadMessage(e, rt.label.split(' (')[0]));
    }
  }
  if (rt.where === 'local') return localStatus();
  return {};
}

/**
 * Esegue codice.
 * req: { code, tests, setup, mode: 'run'|'test', stdin, timeout }
 */
export async function execute(id, req, { onStatus } = {}) {
  const rt = RUNTIMES[id];
  if (!rt) return { error: { message: `Runtime sconosciuto: ${id}` } };
  const timeout = req.timeout || rt.timeout;
  if (rt.where === 'iframe') return runHtml(req, timeout);
  if (rt.where === 'local') return runLocal(id, req, timeout, onStatus);
  const w = workerFor(id);
  if (onStatus) w.onStatus = onStatus;
  try {
    await w.ensure();
  } catch (e) {
    return { stdout: '', error: { message: runtimeLoadMessage(e, rt.label.split(' (')[0]), kind: 'runtime' } };
  }
  if (onStatus) onStatus('In esecuzione…');
  return w.exec({ ...req, ...(rt.flags || {}), runTimeout: rt.runTimeout }, timeout);
}
