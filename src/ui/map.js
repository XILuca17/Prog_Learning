// Mappa di un mondo: percorso a zig-zag di livelli fino al castello del boss.
import { getSave } from '../game/store.js';
import { getWorld, loadLesson } from '../engine/content.js';
import { RUNTIMES } from '../runtimes/registry.js';
import { localStatus } from '../runtimes/local.js';
import { sprite } from '../art/sprites.js';
import { avatarCanvas } from '../art/avatar.js';
import { esc, renderMarkdown } from './markdown.js';
import { whereLabel } from './home.js';
import { sectionPower } from '../game/rules.js';
import { drawBoss, bossFor } from '../art/bosses.js';

const bossImgCache = new Map();
function bossImg(sectionIndex) {
  const b = bossFor({ section: { index: sectionIndex } });
  if (!bossImgCache.has(b.index)) {
    const c = document.createElement('canvas');
    drawBoss(c, b.index, b.color, 3);
    bossImgCache.set(b.index, c.toDataURL());
  }
  return `<img class="px boss-mini" src="${bossImgCache.get(b.index)}" alt="" style="width:60px;height:auto">`;
}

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
    const isBoss = w.bossIndexes.has(lvl);
    const done = !!s.levels[key]?.done;
    const unlocked = isUnlocked(s, w, lvl);
    const x = isBoss ? 50 : XS[(i - w.sections[w.sectionOf[i]].start + 1) % XS.length];
    const bp = s.bossProgress?.[key];
    const stars = done ? Array.from({ length: 3 }, (_, j) => sprite(j < s.levels[key].stars ? 'star' : 'starEmpty', { size: 12 })).join('') : '';
    const cls = ['node', done ? 'done' : '', !unlocked ? 'locked' : '', isBoss ? 'boss' : '', i === current ? 'current' : ''].join(' ');
    const title = isBoss ? `${bossFor({ section: { index: w.sectionOf[i] } }).name}: ${(titles[i] || 'Boss').replace(/^Boss:\s*/, '')}` : titles[i] || `Livello ${lvl}`;
    const inner = isBoss ? bossImg(w.sectionOf[i]) + (bp && !done ? `<span class="tag" style="top:-22px">vite tolte ${bp}/3</span>` : '') : !unlocked ? sprite('lock', { size: 22 }) : `<span>${lvl}</span>`;
    const label = `${isBoss ? 'Boss' : `Livello ${lvl}`}: ${title}${done ? ', completato' : unlocked ? '' : ', bloccato'}`;
    const tag = `<span class="tag">${esc(title)}</span>`;
    const body = `${inner}${stars ? `<span class="stars">${stars}</span>` : ''}${tag}`;
    return { x, section: w.sectionOf[i], html: unlocked ? `<a class="${cls}" href="#/livello/${w.id}/${lvl}" style="left:${x}%" aria-label="${esc(label)}">${body}</a>` : `<span class="${cls}" style="left:${x}%" aria-label="${esc(label)}" role="img">${body}</span>` };
  });
  const rowH = 104;
  const terrains = ['', 'water', 'desert', 'snow', 'lava', 'night', 'forest2'];
  const sectionMaps = w.sections
    .map((sec) => {
      const srows = rows.filter((r) => r.section === sec.index);
      const pts = srows.map((r, i) => `${r.x},${30 + i * rowH + 36}`).join(' ');
      const done = w.levelKeys.slice(sec.start - 1, sec.end).filter((k) => s.levels[k]?.done).length;
      const power = sectionPower(s, w, sec);
      const h = 30 + srows.length * rowH + 40;
      return `<div class="section-head">Sezione ${sec.index + 1}: ${esc(sec.title || '')}<small>${done}/${sec.end - sec.start + 1} completati · ${sprite('sword', { size: 10 })} potenza ${power}${sec.description ? ` · ${esc(sec.description)}` : ''}</small></div>
      <div class="map ${terrains[sec.index % terrains.length]}" style="height:${h}px">
        <svg class="path" viewBox="0 0 100 ${h}" preserveAspectRatio="none" aria-hidden="true">
          <polyline points="${pts}" fill="none" stroke="#e8d7a0" stroke-width="3" stroke-dasharray="4 3" vector-effect="non-scaling-stroke" style="stroke-width:10px"/>
        </svg>
        ${srows.map((r) => `<div class="node-row">${r.html}</div>`).join('')}
      </div>`;
    })
    .join('');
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
    <div class="map-wrap">${sectionMaps}</div>`;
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
