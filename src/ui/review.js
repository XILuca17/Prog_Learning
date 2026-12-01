// Ripasso periodico degli argomenti sbagliati (ripetizione dilazionata).
import { getSave } from '../game/store.js';
import { dueReviews, dayKey } from '../game/rules.js';
import { getWorld, loadLesson } from '../engine/content.js';
import { sprite } from '../art/sprites.js';
import { esc } from './markdown.js';

export async function renderReview(main) {
  const s = getSave();
  const due = dueReviews(s);
  const later = Object.entries(s.review)
    .filter(([, r]) => r.due > dayKey())
    .sort((a, b) => (a[1].due < b[1].due ? -1 : 1));
  const row = async ({ key, box, misses, due: d }, isDue) => {
    const [wid, n] = key.split('/');
    const w = await getWorld(wid);
    const l = await loadLesson(wid, Number(n)).catch(() => null);
    if (!w || !l) return '';
    return `<div class="review-item panel">
      <div><b>${esc(w.name)}</b> · ${esc(l.title)}<br><span class="muted" style="font-size:13px">errori: ${misses} · livello di memoria ${box + 1}/5${isDue ? '' : ` · prossimo ripasso: ${esc(d)}`}</span></div>
      ${isDue ? `<a class="btn small blue" href="#/ripasso/${wid}/${n}">Ripassa</a>` : `<a class="btn small ghost" href="#/ripasso/${wid}/${n}">Anticipa</a>`}
    </div>`;
  };
  main.innerHTML = `<h1>${sprite('brain', { size: 22 })} Ripasso</h1>
    <p>Qui tornano gli esercizi in cui hai sbagliato, a intervalli sempre più lunghi (1, 2, 4, 7, 15 giorni). Ogni ripasso riuscito ti dà <b>punti ed esperienza</b>.</p>
    <h2>Da fare oggi (${due.length})</h2>
    <div class="review-list due"></div>
    <h2>In programma</h2>
    <div class="review-list later"></div>`;
  const dueHtml = (await Promise.all(due.map((r) => row(r, true)))).join('');
  main.querySelector('.due').innerHTML = dueHtml || '<div class="state-empty"><p>Niente da ripassare oggi. Ottimo lavoro! 🎉</p><p class="muted">Gli esercizi sbagliati tornano qui dopo 1, 2, 4, 7 e 15 giorni.</p></div>';
  const laterHtml = (await Promise.all(later.map(([key, r]) => row({ key, ...r }, false)))).join('');
  main.querySelector('.later').innerHTML = laterHtml || '<p class="muted">Nessun ripasso in programma: quando sbagli un esercizio, comparirà qui.</p>';
}
