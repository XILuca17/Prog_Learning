// Prestazioni su un telefono economico simulato (CPU 4x più lenta, rete 4G lenta) sulla build di produzione.
// Uso: node tests/e2e/perf.cjs [url]   (con "npx vite preview --port 4173" attivo)
const { chromium, devices } = require('playwright');
const BASE = process.argv[2] || 'http://localhost:4173/';
(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ ...devices['Pixel 5'] });
  await ctx.addInitScript(() => {
    if (!localStorage.getItem('pixelcode:save:v2')) localStorage.setItem('pixelcode:save:v2', JSON.stringify({ version: 2, xp: 0, levels: {}, settings: { tutorialDone: true } }));
    window.__lcp = 0;
    new PerformanceObserver((l) => l.getEntries().forEach((e) => (window.__lcp = e.startTime))).observe({ type: 'largest-contentful-paint', buffered: true });
    window.__long = 0;
    new PerformanceObserver((l) => l.getEntries().forEach((e) => (window.__long += e.duration - 50))).observe({ type: 'longtask', buffered: true });
  });
  const page = await ctx.newPage();
  const cdp = await ctx.newCDPSession(page);
  await cdp.send('Network.enable');
  await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: (1.6 * 1024 * 1024) / 8, uploadThroughput: (750 * 1024) / 8 });
  await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  const t0 = Date.now();
  await page.goto(BASE, { waitUntil: 'domcontentloaded' });
  await page.waitForSelector('.worlds .cart');
  const home = Date.now() - t0;
  const m = await page.evaluate(() => ({
    lcp: Math.round(window.__lcp),
    js: Math.round(performance.getEntriesByType('resource').filter((r) => r.name.endsWith('.js')).reduce((t, r) => t + (r.transferSize || r.encodedBodySize || 0), 0) / 1024),
    long: Math.round(window.__long),
  }));
  const t1 = Date.now();
  await page.goto(BASE + '#/livello/python/1');
  await page.waitForSelector('.cm-content', { state: 'attached' });
  const level = Date.now() - t1;
  const t2 = Date.now();
  await page.tap('.tabs button[data-tab="code"]').catch(() => {});
  await page.goto(BASE + '#/mondo/python');
  await page.waitForSelector('.node');
  const map = Date.now() - t2;
  console.log(`Telefono economico simulato (CPU ×4, 4G lenta):
  home pronta: ${home} ms (LCP ${m.lcp} ms, JS scaricato ${m.js} KB, blocchi del thread principale ${m.long} ms)
  apertura livello con editor: ${level} ms
  apertura mappa: ${map} ms
  errori JS: ${errors.length ? errors.join(' | ') : 'nessuno'}`);
  await browser.close();
})();
