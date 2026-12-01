// Schermata iniziale: saluto, obiettivi del giorno e mondi (cartucce).
import { getSave } from '../game/store.js';
import { dueReviews, liveStreak, playerLevel } from '../game/rules.js';
import { loadWorlds } from '../engine/content.js';
import { RUNTIMES } from '../runtimes/registry.js';
import { avatarCanvas } from '../art/avatar.js';
import { sprite } from '../art/sprites.js';
import { esc } from './markdown.js';
import { APP_TAGLINE } from '../config.js';

export function whereLabel(rt) {
  if (!rt) return '';
  if (rt.where === 'local') return `<span class="chip warn" title="Serve il runner locale sul Mac">MAC</span>`;
  if (rt.phone === 'heavy') return `<span class="chip" title="Funziona anche sul telefono, ma è pesante">WASM+</span>`;
  return `<span class="chip good" title="Funziona offline anche sul telefono">WASM</span>`;
}

export async function renderHome(main) {
  const s = getSave();
  const worlds = await loadWorlds();
  const due = dueReviews(s).length;
  const streak = liveStreak(s);
  const greetings = ['Pronto a programmare?', 'Un livello al giorno toglie il bug di torno!', 'Il cursore lampeggia: tocca a te.', 'Oggi si compila!'];
  const hello = greetings[new Date().getDate() % greetings.length];
  const totalDone = Object.values(s.levels).filter((l) => l.done).length;
  // Prossimo livello consigliato: il primo non completato nel mondo giocato più di recente.
  let resume = null;
  const recent = Object.entries(s.levels).sort((a, b) => (b[1].lastAt || 0) - (a[1].lastAt || 0))[0];
  if (recent) {
    const w = worlds.find((x) => x.id === recent[0].split('/')[0]);
    if (w) {
      const idx = w.levelKeys.findIndex((k) => !s.levels[k]?.done);
      if (idx !== -1) resume = { w, n: idx + 1 };
    }
  }
  main.innerHTML = `
    <section class="hero">
      <div class="av"></div>
      <div class="bubble">
        <h1>Ciao, ${esc(s.profile.name)}!</h1>
        <p>${hello} <span class="muted">${APP_TAGLINE}</span></p>
        <div class="daily">
          <span class="chip">${sprite('flame', { size: 14 })} Serie: ${streak} ${streak === 1 ? 'giorno' : 'giorni'}</span>
          <span class="chip">${sprite('star', { size: 14 })} Livelli completati: ${totalDone}</span>
          <span class="chip">LV ${playerLevel(s.xp)}</span>
          ${due ? `<a class="btn small blue" href="#/ripasso">${sprite('brain', { size: 14 })} Ripasso: ${due}</a>` : ''}
          ${resume ? `<a class="btn small green" href="#/livello/${resume.w.id}/${resume.n}">${sprite('play', { size: 12 })} Continua ${esc(resume.w.name)}</a>` : ''}
        </div>
      </div>
    </section>
    ${document.documentElement.dataset.touch === 'yes' ? '<aside class="tip only-browser install-tip">📲 Installa PixelCode come app: schermo intero, funziona offline e i progressi restano al sicuro. <a href="#/installa">Scopri come</a></aside>' : ''}
    <h2>Scegli un mondo</h2>
    <div class="worlds">
      ${worlds
        .map((w) => {
          const done = w.levelKeys.filter((k) => s.levels[k]?.done).length;
          const pct = Math.round((done / w.levelKeys.length) * 100);
          const rt = RUNTIMES[w.runtime];
          return `<a class="cart" href="#/mondo/${w.id}" aria-label="Mondo ${esc(w.name)}: ${done} livelli su ${w.levelKeys.length}">
            <div class="label" style="background-color:${esc(w.color || '#3166d6')}">${esc(w.badge || w.name.slice(0, 2).toUpperCase())}</div>
            <div class="title">${esc(w.name)}</div>
            <div class="meta"><span>${done}/${w.levelKeys.length} livelli</span>${whereLabel(rt)}</div>
            <div class="bar" aria-hidden="true"><i style="width:${pct}%"></i></div>
          </a>`;
        })
        .join('')}
    </div>`;
  main.querySelector('.av').appendChild(avatarCanvas(s.profile.avatar, 6));
  if (!getSave().settings.tutorialDone) import('./tutorial.js').then((m) => m.showTutorial());
}
