// Punto di ingresso: shell, router, service worker.
import './styles/main.css';
import { mountShell } from './ui/shell.js';
import { renderHome } from './ui/home.js';
import { renderMap } from './ui/map.js';
// la schermata del livello (con l'editor di codice) si carica solo quando serve
let levelModule = null;
const loadLevel = async () => (levelModule ||= await import('./ui/level.js'));
const renderLevel = async (...args) => (await loadLevel()).renderLevel(...args);
const leaveLevel = () => levelModule?.leaveLevel();
import { renderReview } from './ui/review.js';
import { renderProfile } from './ui/profile.js';
import { renderShop } from './ui/shop.js';
import { renderCollection } from './ui/collection.js';
import { renderSettings } from './ui/settings.js';
import { getSave } from './game/store.js';
import { setMusic } from './audio/sfx.js';
import { esc } from './ui/markdown.js';
import { pageLoadMessage } from './engine/net-errors.js';
import { setupHealth, setupServiceWorker } from './ui/app-health.js';
import { setupInstall, renderInstall } from './ui/install.js';
import { setupKeyboardDock } from './ui/keyboard.js';

import { watchDevice } from './ui/device.js';

watchDevice(() => {
  // passando da telefono a computer (o viceversa) ridisegniamo la schermata corrente
  if (!/^#\/livello|^#\/ripasso\//.test(location.hash)) route();
});
const main = mountShell(document.getElementById('app'));
// i blocchi di codice che scorrono devono essere raggiungibili anche da tastiera (accessibilità)
new MutationObserver(() => main.querySelectorAll('pre:not([tabindex])').forEach((p) => p.setAttribute('tabindex', '0'))).observe(main, { childList: true, subtree: true });

const routes = [
  [/^#?\/?$/, () => renderHome(main)],
  [/^#\/mondo\/([\w-]+)$/, (m) => renderMap(main, m[1])],
  [/^#\/livello\/([\w-]+)\/(\d+)$/, (m) => renderLevel(main, m[1], Number(m[2]))],
  [/^#\/ripasso$/, () => renderReview(main)],
  [/^#\/ripasso\/([\w-]+)\/(\d+)$/, (m) => renderLevel(main, m[1], Number(m[2]), { review: true })],
  [/^#\/profilo$/, () => renderProfile(main)],
  [/^#\/pet$/, () => renderCollection(main)],
  [/^#\/negozio$/, () => renderShop(main)],
  [/^#\/impostazioni$/, () => renderSettings(main)],
  [/^#\/installa$/, () => renderInstall(main)],
  [/^#\/__selftest(?:\/([\w,-]+))?$/, async (m) => (await import('./ui/selftest.js')).renderSelfTest(main, m[1])],
];

async function route() {
  leaveLevel();
  document.querySelectorAll('.modal-back').forEach((m) => m.remove());
  const h = location.hash || '#/';
  main.innerHTML = '<p class="loading">Caricamento</p>';
  window.scrollTo(0, 0);
  for (const [re, fn] of routes) {
    const m = h.match(re);
    if (m) {
      try {
        await fn(m);
      } catch (e) {
        console.error(e);
        main.innerHTML = `<div class="panel state-error" role="alert"><h1>Ops!</h1><p>${esc(pageLoadMessage(e))}</p><div class="toolbar"><button class="btn green" data-retry>Riprova</button><a class="btn ghost" href="#/">Torna ai mondi</a></div></div>`;
        main.querySelector('[data-retry]').onclick = () => route();
      }
      main.focus({ preventScroll: true });
      return;
    }
  }
  main.innerHTML = '<p>Pagina non trovata. <a href="#/">Torna ai mondi</a></p>';
}
window.addEventListener('hashchange', route);
route();

// La musica parte solo dopo un'interazione (regole dei browser).
window.addEventListener('pointerdown', () => getSave().settings.music && setMusic(true), { once: true });

setupInstall();
setupKeyboardDock();
setupHealth();
setupServiceWorker();
