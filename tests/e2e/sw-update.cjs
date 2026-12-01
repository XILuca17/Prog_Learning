// Verifica del service worker sulla build di produzione.
// Uso: npx vite build && npx vite preview --port 4173 --strictPort (in un altro terminale), poi:
//   node tests/e2e/sw-update.cjs http://localhost:4173/
const { chromium } = require('playwright');
const { execFileSync } = require('node:child_process');
const BASE = process.argv[2] || 'http://localhost:4173/';
const results = [];
const ok = (n, c, x = '') => results.push(`${c ? '✔' : '✘'} ${n}${x ? ` — ${x}` : ''}`);

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext();
  // tutorial già visto (altrimenti la sua finestra copre l'avviso di aggiornamento)
  await ctx.addInitScript(() => {
    if (!localStorage.getItem('pixelcode:save:v2')) localStorage.setItem('pixelcode:save:v2', JSON.stringify({ version: 2, xp: 0, levels: {}, settings: { tutorialDone: true } }));
  });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  await page.goto(BASE);
  await page.waitForFunction(() => navigator.serviceWorker?.controller, null, { timeout: 30000 }).catch(() => {});
  if (!(await page.evaluate(() => !!navigator.serviceWorker.controller))) {
    await page.reload();
    await page.waitForFunction(() => navigator.serviceWorker?.controller, null, { timeout: 30000 });
  }
  const v1 = await page.evaluate(() => navigator.serviceWorker.controller.scriptURL);
  ok('service worker attivo', !!v1, v1.split('?')[1]);
  // attendo che le lezioni siano salvate per l'offline
  const countContent = () => page.evaluate(async () => (await (await caches.open('pixelcode-content')).keys()).length);
  let nContent = 0;
  for (let i = 0; i < 60 && (nContent = await countContent()) < 300; i++) await page.waitForTimeout(1000);
  ok('lezioni salvate per l\'offline', nContent > 100, `${nContent} file`);

  // offline: una lezione mai aperta si apre lo stesso
  await ctx.setOffline(true);
  await page.goto(BASE + '#/livello/ruby/7');
  await page.waitForTimeout(2500);
  const title = (await page.textContent('#main h1').catch(() => '')) || '';
  ok('offline: lezione mai aperta disponibile', title && !/Ops/.test(title), title.trim().slice(0, 50));
  await page.goto(BASE);
  await page.reload();
  await page.waitForTimeout(1500);
  ok('offline: l\'app si riapre (ricaricando)', await page.isVisible('.hud'));
  await ctx.setOffline(false);

  // nuova build → avviso di aggiornamento, non attivazione automatica
  execFileSync('npx', ['vite', 'build'], { stdio: 'ignore' });
  // l'app controlla version.json quando torna in primo piano
  await page.evaluate(() => document.dispatchEvent(new Event('visibilitychange')));
  await page.waitForSelector('#update-banner', { timeout: 30000 }).catch(() => {});
  const dbg = await page.evaluate(async () => ({ srv: await (await fetch('./version.json?t=' + Date.now(), { cache: 'no-store' })).text(), ctrl: navigator.serviceWorker.controller?.scriptURL, vis: document.visibilityState, banners: [...document.querySelectorAll('.app-banner')].map((b) => b.id + ':' + b.textContent) }));
  ok('nuova versione → avviso "Aggiorna"', await page.isVisible('#update-banner'), JSON.stringify(dbg));
  ok('la versione vecchia resta attiva finché non si sceglie', (await page.evaluate(() => navigator.serviceWorker.controller.scriptURL)) === v1);
  if (!(await page.isVisible('#update-banner'))) {
    console.log(results.join('\n'));
    process.exit(1);
  }
  await page.click('#update-banner .btn.green');
  await page.waitForTimeout(4000);
  const v2 = await page.evaluate(() => navigator.serviceWorker.controller?.scriptURL);
  ok('dopo "Aggiorna" è attiva la nuova versione', v2 && v2 !== v1, v2 && v2.split('?')[1]);
  const keys = await page.evaluate(() => caches.keys());
  ok('cache della versione vecchia cancellata', keys.filter((k) => k.startsWith('pixelcode-app-')).length === 1, keys.join(', '));
  ok('nessun errore JavaScript', errors.length === 0, errors.join(' | ').slice(0, 200));
  console.log(results.join('\n'));
  await browser.close();
  process.exit(results.some((r) => r.startsWith('✘')) ? 1 : 0);
})();
