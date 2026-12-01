import { defineConfig } from 'vite';
import fs from 'node:fs';
import path from 'node:path';

const CONTENT = path.resolve('content');

// Serve /content in sviluppo e lo copia nella build: le lezioni restano file separati.
function contentPlugin() {
  return {
    name: 'pixelcode-content',
    configureServer(server) {
      server.middlewares.use('/content', (req, res, next) => {
        const file = path.join(CONTENT, decodeURIComponent(req.url.split('?')[0]));
        if (!file.startsWith(CONTENT) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) return next();
        res.setHeader('Content-Type', file.endsWith('.json') ? 'application/json' : 'text/markdown; charset=utf-8');
        res.setHeader('Cache-Control', 'no-store');
        fs.createReadStream(file).pipe(res);
      });
    },
    writeBundle(opts) {
      fs.cpSync(CONTENT, path.join(opts.dir, 'content'), { recursive: true });
    },
  };
}

// @php-wasm/web importa tutte le versioni di PHP: teniamo solo la 8.3 (variante asyncify).
function phpSlim() {
  const stub = '\0php-stub';
  return {
    name: 'pixelcode-php-slim',
    enforce: 'pre',
    resolveId(id, importer) {
      if (/^@php-wasm\/web-(?!8-3$)\d-\d$/.test(id)) return stub;
      if (id === 'wasm-feature-detect' && importer && importer.includes('@php-wasm')) return '\0php-nojspi';
      if (importer && importer.includes('web-8-3') && /jspi\/php_8_3\.js$/.test(id)) return path.resolve('node_modules/@php-wasm/web-8-3/asyncify/php_8_3.js');
      if (/extensions\/intl\/intl\.so\?url$/.test(id) || /intl\.so$/.test(id) || /icu\.dat$/.test(id)) return stub;
      return null;
    },
    transform(code, id) {
      if (/@php-wasm\/web-8-3\/asyncify\/php_8_3\.js/.test(id)) return code.replace(/from '(\.\/[^']+\.wasm)'/, "from '$1?url'");
      return null;
    },
    load(id) {
      if (id === '\0php-nojspi') return 'export const jspi = async () => false;';
      if (id === stub) return 'export default ""; export function getPHPLoaderModule(){ throw new Error("Versione PHP non inclusa"); } export function getIntlExtensionPath(){ return ""; }';
      return null;
    },
  };
}

// Identificativo della build: versiona il service worker e le sue cache, e finisce in version.json
// (l'app lo controlla per sapere se è uscita una versione nuova).
const BUILD_ID = new Date().toISOString().replace(/[-:.TZ]/g, '').slice(0, 14);
function versionFile() {
  return {
    name: 'pixelcode-version',
    writeBundle(opts) {
      fs.writeFileSync(path.join(opts.dir, 'version.json'), JSON.stringify({ build: BUILD_ID }));
      // file leggeri dell'app (script, stili, font) da salvare subito per l'uso offline;
      // i linguaggi pesanti (WebAssembly, compilatore TypeScript) si salvano solo quando si usano
      const dir = path.join(opts.dir, 'assets');
      const files = fs.readdirSync(dir).filter((f) => /\.(js|css|woff2)$/.test(f) && fs.statSync(path.join(dir, f)).size <= 700 * 1024);
      fs.writeFileSync(path.join(opts.dir, 'precache.json'), JSON.stringify(files.map((f) => `./assets/${f}`)));
    },
  };
}

export default defineConfig({
  base: './',
  define: { __BUILD_ID__: JSON.stringify(BUILD_ID) },
  plugins: [contentPlugin(), phpSlim(), versionFile()],
  worker: { format: 'es', plugins: () => [phpSlim()] },
  build: { target: 'es2022', chunkSizeWarningLimit: 12000, assetsInlineLimit: 0 },
  optimizeDeps: { exclude: ['@yowasp/clang', '@php-wasm/web', '@ruby/wasm-wasi', 'pyodide'] },
  server: {
    proxy: { '/api': 'http://127.0.0.1:5178' },
  },
});
