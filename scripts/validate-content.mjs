// Valida TUTTE le lezioni eseguendole davvero in Chromium:
//  - la soluzione deve superare i test
//  - il codice iniziale non deve superarli
// Uso: npm run validate [-- --url http://127.0.0.1:5178/ --worlds python,sql]
// Richiede Playwright (npm i -D playwright && npx playwright install chromium).
import { spawn } from 'node:child_process';

const args = Object.fromEntries(
  process.argv.slice(2).reduce((acc, a, i, arr) => (a.startsWith('--') ? [...acc, [a.slice(2), arr[i + 1]]] : acc), []),
);
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
let chromium;
try {
  ({ chromium } = require('playwright'));
} catch {
  console.error('Serve Playwright: npm i -D playwright && npx playwright install chromium');
  process.exit(2);
}

let server = null;
let url = args.url;
if (!url) {
  // avvia il runner locale (che serve anche l'app compilata)
  server = spawn(process.execPath, ['runner/server.mjs', '--port', '5199'], { stdio: ['ignore', 'pipe', 'inherit'] });
  await new Promise((res) => server.stdout.on('data', (d) => String(d).includes('PixelCode') && res()));
  url = 'http://127.0.0.1:5199/';
}
const browser = await chromium.launch();
const page = await browser.newPage();
page.on('pageerror', (e) => console.error('[pagina]', e.message));
const target = `${url.replace(/#.*$/, '')}#/__selftest${args.worlds ? '/' + args.worlds : ''}`;
console.log('Apro', target);
await page.goto(target);
let printed = 0;
const t0 = Date.now();
for (;;) {
  const st = await page.evaluate(() => window.__selftest && { done: window.__selftest.done, results: window.__selftest.results });
  if (st) {
    for (const r of st.results.slice(printed)) {
      console.log(`${r.ok ? '✔' : '✘'} ${r.key.padEnd(14)} ${r.type.padEnd(8)} ${String(r.ms).padStart(6)} ms  ${r.title}`);
      for (const p of r.problems) console.log('      → ' + p);
    }
    printed = st.results.length;
    if (st.done) {
      const bad = st.results.filter((r) => !r.ok);
      console.log(`\n${st.results.length - bad.length}/${st.results.length} livelli OK in ${Math.round((Date.now() - t0) / 1000)} s`);
      await browser.close();
      server?.kill();
      process.exit(bad.length ? 1 : 0);
    }
  }
  await new Promise((r) => setTimeout(r, 1000));
}
