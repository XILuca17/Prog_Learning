// Test end-to-end della Fase 1 (affidabilità). Uso: node tests/e2e/phase1.cjs [url]
// Richiede il server di sviluppo (npx vite) e Playwright installato nel sistema.
const { chromium } = require('playwright');
const BASE = process.argv[2] || 'http://localhost:5173/';
const KEY = 'pixelcode:save:v2';
const results = [];
const ok = (name, cond, extra = '') => results.push(`${cond ? '✔' : '✘'} ${name}${extra ? ` — ${extra}` : ''}`);

// Scrive nel localStorage da una pagina dello stesso sito che NON avvia l'app: così l'app,
// chiudendosi, non sovrascrive i dati preparati (come succederebbe con un vero dispositivo).
async function writeStorage(page, entries) {
  await page.goto(BASE + 'manifest.webmanifest');
  await page.evaluate((entries) => {
    for (const [k, v] of Object.entries(entries)) localStorage.setItem(k, v);
  }, entries);
}
async function seed(page, mutate) {
  await page.goto(BASE + 'manifest.webmanifest');
  const cur = await page.evaluate((KEY) => localStorage.getItem(KEY), KEY);
  const s = JSON.parse(cur || 'null') || { version: 2, xp: 0, levels: {}, drafts: {} };
  mutate(s);
  await writeStorage(page, { [KEY]: JSON.stringify(s) });
}
const readSave = (page) => page.evaluate((KEY) => JSON.parse(localStorage.getItem(KEY)), KEY);

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1100, height: 900 } });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  await page.goto(BASE);
  await page.waitForTimeout(1000);

  // 1) Doppio/triplo clic su "Attacca" con la soluzione giusta: il boss perde UNA sola vita
  const bossN = await page.evaluate(async () => {
    const { getWorld, loadLesson } = await import('/src/engine/content.js');
    const w = await getWorld('python');
    const n = [...w.bossIndexes][0];
    window.__sol = (await loadLesson('python', n)).solution;
    return n;
  });
  const sol = await page.evaluate(() => window.__sol);
  await seed(page, (s) => {
    for (let i = 1; i < bossN; i++) s.levels['python/' + i] = { done: true, stars: 3, points: 400, type: 'code' };
    s.drafts['python/' + bossN] = sol;
    s.fight = null;
    s.bossProgress = {};
  });
  await page.goto(`${BASE}#/livello/python/${bossN}`);
  await page.reload();
  await page.waitForSelector('[data-act="check"]');
  await page.waitForTimeout(3000);
  const btn = page.locator('[data-act="check"]');
  // tre clic nello stesso istante (come un dito che tocca più volte)
  await page.evaluate(() => {
    const b = document.querySelector('[data-act="check"]');
    b.click();
    b.click();
    b.click();
  });
  await page.waitForTimeout(9000);
  let s = await readSave(page);
  ok('triplo clic su Attacca → una sola fase superata', s.bossProgress[`python/${bossN}`] === 1, `fase salvata: ${s.bossProgress[`python/${bossN}`]}`);

  // 2) Doppio clic con risposta sbagliata: danno UNA volta sola
  await seed(page, (s) => {
    s.drafts['python/' + bossN] = 'x = 1';
    s.fight = null;
    s.bossProgress = {};
  });
  await page.goto(`${BASE}#/livello/python/${bossN}`);
  await page.waitForTimeout(3500);
  await page.evaluate(() => {
    const b = document.querySelector('[data-act="check"]');
    b.click();
    b.click();
  });
  await page.waitForTimeout(6000);
  s = await readSave(page);
  ok('doppio clic con errore → danno applicato una volta', s.fight && s.fight.pv === 75, `PV: ${s.fight && s.fight.pv}`);

  // 3) Bozza: scrivo e ricarico SUBITO (prima del salvataggio ritardato)
  await page.goto(`${BASE}#/livello/python/2`);
  await page.reload();
  await page.waitForSelector('.cm-content, textarea');
  await page.goto(`${BASE}#/livello/python/1`);
  await page.waitForSelector('.cm-content');
  await page.click('.cm-content');
  await page.keyboard.press('Control+A');
  await page.keyboard.type('print("bozza-salvata")');
  await page.reload(); // subito
  await page.waitForSelector('.cm-content');
  await page.waitForTimeout(800);
  const txt = await page.textContent('.cm-content');
  ok('bozza conservata anche ricaricando subito', txt.includes('bozza-salvata'), txt.slice(0, 40));

  // 4) Salvataggio corrotto con copia di riserva valida
  await page.goto(BASE + 'manifest.webmanifest');
  const good = await readSave(page);
  good.xp = 777;
  await writeStorage(page, { [KEY + ':riserva']: JSON.stringify(good), [KEY]: '{"rotto":' });
  await page.goto(BASE);
  await page.waitForTimeout(1500);
  const toastTxt = (await page.textContent('.toasts')) || '';
  s = await readSave(page);
  const corrupt = await page.evaluate(() => Object.keys(localStorage).filter((k) => k.includes(':corrotto:')).length);
  ok('salvataggio corrotto → recuperato dalla riserva', s.xp === 777 && /riserva/.test(toastTxt), `xp ${s.xp}, avviso: ${toastTxt.slice(0, 80)}`);
  ok('copia del salvataggio corrotto conservata', corrupt >= 1);

  // 5) Ciclo infinito: timeout e gioco ancora utilizzabile
  await seed(page, (s) => (s.drafts['python/1'] = 'while True:\n    pass'));
  await page.goto(`${BASE}#/livello/python/1`);
  await page.reload();
  await page.waitForTimeout(3000);
  const t0 = Date.now();
  await page.click('[data-act="run"]');
  await page.waitForFunction(() => /Tempo scaduto/.test(document.querySelector('.console')?.textContent || ''), null, { timeout: 30000 });
  ok('ciclo infinito fermato dal timeout', true, `${Math.round((Date.now() - t0) / 1000)} s`);
  await seed(page, (s) => (s.drafts['python/1'] = 'print(1 + 1)'));
  await page.goto(`${BASE}#/livello/python/1`);
  await page.waitForTimeout(3000);
  await page.click('[data-act="run"]');
  await page.waitForFunction(() => /\b2\b/.test(document.querySelector('.console .stdout')?.textContent || ''), null, { timeout: 30000 });
  ok('dopo il timeout il linguaggio riparte', true);

  // 6) Offline: avviso e pagina non disponibile spiegata
  await ctx.setOffline(true);
  await page.evaluate(() => window.dispatchEvent(new Event('offline')));
  await page.waitForTimeout(300);
  ok('avviso "sei offline"', await page.isVisible('#offline-banner'));
  await page.goto(`${BASE}#/livello/ruby/1`).catch(() => {});
  await page.waitForTimeout(2500);
  const body = (await page.textContent('#main')) || '';
  ok('lezione mai aperta offline → messaggio chiaro + Riprova', /offline|connessione|Riprova/i.test(body), body.replace(/\s+/g, ' ').slice(0, 90));
  await ctx.setOffline(false);

  ok('nessun errore JavaScript non gestito', errors.length === 0, errors.join(' | ').slice(0, 200));
  console.log(results.join('\n'));
  await browser.close();
  process.exit(results.some((r) => r.startsWith('✘')) ? 1 : 0);
})();
