// Suite di schermate: telefono, tablet e desktop (verticale e orizzontale), da 320 a 2560 px.
// Per ogni schermata controlla: niente scorrimento orizzontale, aree toccabili ≥ 44px sui touch,
// nessun errore in console, accessibilità (axe-core: violazioni serie/critiche). Salva gli screenshot.
// Uso: node tests/e2e/screens.cjs [url] [chromium|webkit]
const pw = require('playwright');
const fs = require('node:fs');
const path = require('node:path');
const BASE = process.argv[2] || 'http://localhost:5173/';
const ENGINE = process.argv[3] || 'chromium';
const AXE = fs.readFileSync(path.join(__dirname, '../../node_modules/axe-core/axe.min.js'), 'utf8');
const OUT = path.join(__dirname, 'screenshots');
fs.mkdirSync(OUT, { recursive: true });

const VIEWPORTS = [
  { name: 'tel-320', width: 320, height: 568, touch: true },
  { name: 'tel-390', width: 390, height: 844, touch: true },
  { name: 'tel-390-oriz', width: 844, height: 390, touch: true },
  { name: 'tablet-768', width: 768, height: 1024, touch: true },
  { name: 'tablet-1024-oriz', width: 1024, height: 768, touch: true },
  { name: 'desktop-1440', width: 1440, height: 900, touch: false },
  { name: 'desktop-2560', width: 2560, height: 1440, touch: false },
];
const PAGES = [
  ['home', '#/'],
  ['mappa', '#/mondo/python'],
  ['livello', '#/livello/python/2'],
  ['codice', '#/livello/python/1', 'code'],
  ['tabella-sql', '#/livello/sql/4', 'code'],
  ['boss', '#/livello/python/8'],
  ['negozio', '#/negozio'],
  ['pet', '#/pet'],
  ['profilo', '#/profilo'],
  ['opzioni', '#/impostazioni'],
  ['installa', '#/installa'],
  ['ripasso', '#/ripasso'],
];

(async () => {
  const browser = await pw[ENGINE].launch();
  const problems = [];
  let checked = 0;
  for (const vp of VIEWPORTS) {
    const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, hasTouch: vp.touch, isMobile: vp.touch && vp.width < 900, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    const errors = [];
    page.on('pageerror', (e) => errors.push(e.message));
    page.on('console', (m) => m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text()) && errors.push(m.text()));
    // salvataggio di prova: primi livelli completati, boss sbloccato, un pet
    await page.goto(BASE + 'manifest.webmanifest');
    await page.evaluate(() => {
      const levels = {};
      for (let i = 1; i <= 7; i++) levels['python/' + i] = { done: true, stars: 3, points: 400, type: 'code' };
      levels['sql/3'] = { done: true, stars: 2, points: 300, type: 'code' };
      localStorage.setItem('pixelcode:save:v2', JSON.stringify({ version: 2, xp: 300, levels, drafts: {}, pets: { owned: { gufo: { fragments: 0 } }, fragments: 0 }, profile: { name: 'Test', avatar: { pet: 'gufo' }, owned: ['nessuno'] }, settings: { tutorialDone: true } }));
    });
    for (const [name, hash, tab] of PAGES) {
      await page.goto(BASE + hash);
      await page.waitForTimeout(1600);
      if (tab && vp.width <= 900) await page.click(`.tabs button[data-tab="${tab}"]`).catch(() => {});
      await page.waitForTimeout(200);
      checked++;
      const r = await page.evaluate((touch) => {
        const out = {};
        out.overflow = document.documentElement.scrollWidth - window.innerWidth;
        if (touch) {
          out.small = [...document.querySelectorAll('button, a.btn, [role="tab"], input[type="checkbox"], .node, .keys button, .bottom-nav a')]
            .filter((el) => {
              const r = el.getBoundingClientRect();
              const st = getComputedStyle(el);
              return r.width > 0 && r.height > 0 && st.visibility !== 'hidden' && st.display !== 'none' && (r.width < 44 || r.height < 44) && !el.closest('.cm-editor, .tbl-grid, .order-list .arrows');
            })
            .slice(0, 6)
            .map((el) => `${el.tagName.toLowerCase()}.${[...el.classList].join('.')}「${(el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 14)}」${Math.round(el.getBoundingClientRect().width)}x${Math.round(el.getBoundingClientRect().height)}`);
        }
        return out;
      }, vp.touch);
      if (r.overflow > 1) problems.push(`${vp.name} ${name}: scorrimento orizzontale di ${r.overflow}px`);
      if (r.small?.length) problems.push(`${vp.name} ${name}: aree toccabili < 44px: ${r.small.join(', ')}`);
      if (vp.name === 'tel-390' || vp.name === 'desktop-1440') {
        await page.addScriptTag({ content: AXE });
        const axe = await page.evaluate(async () => {
          const res = await window.axe.run(document, { resultTypes: ['violations'], rules: { 'region': { enabled: false } } });
          return res.violations.filter((v) => v.impact === 'serious' || v.impact === 'critical').map((v) => `${v.id} (${v.nodes.length}): ${v.nodes[0]?.target?.join(' ')}`);
        });
        if (axe.length) problems.push(`${vp.name} ${name}: accessibilità → ${axe.join(' | ')}`);
      }
      await page.screenshot({ path: path.join(OUT, `${ENGINE}-${vp.name}-${name}.png`) });
    }
    if (errors.length) problems.push(`${vp.name}: errori console → ${[...new Set(errors)].join(' | ').slice(0, 300)}`);
    await ctx.close();
  }
  await browser.close();
  console.log(`${checked} schermate controllate (${ENGINE}).`);
  console.log(problems.length ? problems.map((p) => '✘ ' + p).join('\n') : '✔ nessun problema trovato');
  process.exit(problems.length ? 1 : 0);
})();
