// Mappa di un mondo: percorso a zig-zag di livelli fino al castello del boss.
import { getSave } from '../game/store.js';
import { getWorld, loadLesson } from '../engine/content.js';
import { RUNTIMES } from '../runtimes/registry.js';
import { localStatus } from '../runtimes/local.js';
import { sprite } from '../art/sprites.js';
import { avatarCanvas } from '../art/avatar.js';
import { esc, renderMarkdown } from './markdown.js';
import { whereLabel } from './home.js';

const XS = [50, 72, 78, 56, 30, 22, 44, 70, 76, 52, 28, 24];

export function isUnlocked(save, world, n) {
  if (n === 1) return true;
  return !!save.levels[world.levelKeys[n - 2]]?.done || !!save.levels[world.levelKeys[n - 1]]?.done;
}

export async function renderMap(main, worldId) {
  const s = getSave();
  const w = await getWorld(worldId);
  if (!w) {
    main.innerHTML = `<p>Mondo non trovato. <a href="#/">Torna ai mondi</a></p>`;
    return;
  }
  const rt = RUNTIMES[w.runtime];
  const titles = (await Promise.all(w.levelKeys.map((_, i) => loadLesson(w.id, i + 1).catch(() => null)))).map((l) => l?.title);
  const n = w.levelKeys.length;
  const current = w.levelKeys.findIndex((k) => !s.levels[k]?.done);
  const rows = w.levelKeys.map((key, i) => {
    const lvl = i + 1;
    const isBoss = !!w.boss && lvl === n;
    const done = !!s.levels[key]?.done;
    const unlocked = isUnlocked(s, w, lvl);
    const x = isBoss ? 50 : XS[i % XS.length];
    const stars = done ? Array.from({ length: 3 }, (_, j) => sprite(j < s.levels[key].stars ? 'star' : 'starEmpty', { size: 12 })).join('') : '';
    const cls = ['node', done ? 'done' : '', !unlocked ? 'locked' : '', isBoss ? 'boss' : '', i === current ? 'current' : ''].join(' ');
    const title = titles[i] || (isBoss ? 'Boss' : `Livello ${lvl}`);
    const inner = isBoss ? sprite('castle', { size: 60 }) : !unlocked ? sprite('lock', { size: 22 }) : `<span>${lvl}</span>`;
    const label = `${isBoss ? 'Boss finale' : `Livello ${lvl}`}: ${title}${done ? ', completato' : unlocked ? '' : ', bloccato'}`;
    const tag = `<span class="tag">${esc(title)}</span>`;
    const body = `${inner}${stars ? `<span class="stars">${stars}</span>` : ''}${tag}`;
    return { x, html: unlocked ? `<a class="${cls}" href="#/livello/${w.id}/${lvl}" style="left:${x}%" aria-label="${esc(label)}">${body}</a>` : `<span class="${cls}" style="left:${x}%" aria-label="${esc(label)}" role="img">${body}</span>` };
  });
  const rowH = 104;
  const pts = rows.map((r, i) => `${r.x},${30 + i * rowH + 36}`).join(' ');
  main.innerHTML = `
    <div class="map-head">
      <div>
        <a href="#/" class="btn small ghost">← Mondi</a>
      </div>
      <div class="chip">${whereLabel(rt)} ${esc(rt?.label || '')}</div>
    </div>
    <h1>Mondo ${esc(w.name)}</h1>
    <div class="lesson intro"></div>
    <div class="runner-warning"></div>
    <div class="map${w.terrain === 'water' ? ' water' : ''}" style="height:${30 + rows.length * rowH + 40}px">
      <svg class="path" viewBox="0 0 100 ${30 + rows.length * rowH + 40}" preserveAspectRatio="none" aria-hidden="true">
        <polyline points="${pts}" fill="none" stroke="#e8d7a0" stroke-width="3" stroke-dasharray="4 3" vector-effect="non-scaling-stroke" style="stroke-width:10px"/>
      </svg>
      ${rows.map((r) => `<div class="node-row">${r.html}</div>`).join('')}
    </div>`;
  main.querySelector('.intro').innerHTML = await renderMarkdown(w.description || '');
  if (current !== -1) {
    const node = main.querySelectorAll('.node-row')[current]?.querySelector('.node');
    if (node && !node.classList.contains('boss')) {
      const c = avatarCanvas(s.profile.avatar, 3, 'hero-mini');
      node.appendChild(c);
    }
  }
  if (rt?.where === 'local') {
    const st = await localStatus();
    const box = main.querySelector('.runner-warning');
    const lang = st.languages?.[w.runtime];
    if (!st.ok) {
      box.innerHTML = `<aside class="tip">Questo mondo usa i compilatori installati sul Mac tramite il <b>runner locale</b>. Le lezioni si possono leggere sempre, ma per eseguire il codice avvia <code>npm start</code> sul Mac. Sul telefono: <a href="#/impostazioni">Impostazioni → Runner locale</a>.</aside>`;
    } else if (lang && !lang.available) {
      box.innerHTML = `<aside class="tip">Runner attivo, ma manca la toolchain: ${esc(lang.install || '')}</aside>`;
    }
  }
}
