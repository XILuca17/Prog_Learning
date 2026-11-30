// Copia i runtime WebAssembly da node_modules/vendor in public/runtimes
// (serviti come file statici e messi in cache dal service worker per l'uso offline).
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const nm = (...p) => path.join(root, 'node_modules', ...p);
const out = (...p) => path.join(root, 'public', 'runtimes', ...p);

function copy(src, dst) {
  fs.mkdirSync(path.dirname(dst), { recursive: true });
  if (fs.existsSync(dst) && fs.statSync(dst).size === fs.statSync(src).size) return;
  fs.copyFileSync(src, dst);
}

// Python (Pyodide)
for (const f of ['pyodide.mjs', 'pyodide.asm.mjs', 'pyodide.asm.wasm', 'python_stdlib.zip', 'pyodide-lock.json', 'pyodide.js'])
  if (fs.existsSync(nm('pyodide', f))) copy(nm('pyodide', f), out('pyodide', f));

// SQL (sql.js)
copy(nm('sql.js', 'dist', 'sql-wasm-browser.wasm'), out('sqljs', 'sql-wasm-browser.wasm'));

// TypeScript: file di libreria standard per il controllo dei tipi
for (const f of fs.readdirSync(nm('typescript', 'lib')))
  if (/^lib\.(es\d{4}|es5|decorators)[\w.]*\.d\.ts$/.test(f)) copy(nm('typescript', 'lib', f), out('ts', f));

// Ruby
copy(nm('@ruby', '3.4-wasm-wasi', 'dist', 'ruby+stdlib.wasm'), out('ruby', 'ruby+stdlib.wasm'));

// C / C++ (Clang/LLVM compilato in WebAssembly)
for (const f of fs.readdirSync(nm('@yowasp', 'clang', 'gen'))) copy(nm('@yowasp', 'clang', 'gen', f), out('clang', f));

// Go (interprete yaegi, compilato da tools/go-wasm)
const goDst = out('go', 'yaegi.wasm');
const goSrc = path.join(root, 'vendor', 'yaegi.wasm.gz');
if (!fs.existsSync(goDst) || fs.statSync(goDst).mtimeMs < fs.statSync(goSrc).mtimeMs) {
  fs.mkdirSync(path.dirname(goDst), { recursive: true });
  fs.writeFileSync(goDst, zlib.gunzipSync(fs.readFileSync(goSrc)));
}
copy(path.join(root, 'vendor', 'wasm_exec.js'), out('go', 'wasm_exec.js'));

// Icone dell'app (generate da codice, pixel art originale)
await import('./make-icons.mjs');

console.log('Runtime copiati in public/runtimes');
