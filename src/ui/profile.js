// Profilo: personaggio personalizzabile, statistiche e badge.
import { getSave, update } from '../game/store.js';
import { BADGES, SHOP, TITLE_NAMES, playerLevel, xpForLevel, liveStreak, totalPoints, bossesDefeated, lockedReason } from '../game/rules.js';
import {
  drawAvatar, drawPet, SKINS, HAIR_COLORS, SHIRTS, PANTS, SHOES, HAIR_STYLES, HATS, ACCS, PATTERNS, CAPES, PETS, BACKGROUNDS, EFFECTS,
} from '../art/avatar.js';
import { sprite } from '../art/sprites.js';
import { esc } from './markdown.js';
import { sfx } from '../audio/sfx.js';

const POSES = ['idle', 'up', 'walk', 'attack', 'jump'];

export function renderProfile(main) {
  const s = getSave();
  const a = s.profile.avatar;
  const lvl = playerLevel(s.xp);
  const done = Object.values(s.levels).filter((l) => l.done);
  const has = (id) => id === 'nessuno' || s.profile.owned.includes(id);
  const swatch = (arr, field) =>
    `<div class="swatches">${arr.map((c, i) => `<button type="button" style="background:${c}" aria-label="Colore ${i + 1}" aria-pressed="${(a[field] ?? 0) === i}" data-f="${field}" data-v="${i}"></button>`).join('')}</div>`;
  const choices = (obj, field, defaultOwned = []) =>
    `<div class="choices">${Object.entries(obj)
      .map(([id, name]) => {
        const owned = has(id) || defaultOwned.includes(id);
        return `<button type="button" data-f="${field}" data-v="${id}" aria-pressed="${a[field] === id}" ${owned ? '' : 'disabled title="Si compra nel negozio"'}>${esc(name)}${owned ? '' : ' 🔒'}</button>`;
      })
      .join('')}</div>`;
  const titles = Object.entries(TITLE_NAMES).filter(([id]) => {
    const it = SHOP.find((x) => x.id === id);
    return !it || !lockedReason(s, it);
  });
  main.innerHTML = `<h1>Profilo</h1>
  <div class="profile-grid">
    <div class="panel avatar-stage">
      <div class="bg-preview bg-${a.bg || 'nessuno'}"><canvas class="avatar-big"></canvas><canvas class="pet"></canvas></div>
      <button class="btn small ghost" data-pose>Cambia posa</button>
      <label class="pixel" for="pname" style="font-size:9px">Nome</label>
      <input id="pname" type="text" maxlength="20" value="${esc(s.profile.name)}" style="font-family:var(--font-mono);font-size:16px;background:var(--code-bg);color:var(--fg);border:2px solid var(--line);padding:8px;width:100%;text-align:center">
      <div class="chip">«${esc(TITLE_NAMES[a.title] || 'Apprendista')}»</div>
      <div class="chip">LV ${lvl} · ${s.xp}/${xpForLevel(lvl + 1)} XP</div>
    </div>
    <div class="panel">
      <div class="opt-row"><label class="l">Pelle</label>${swatch(SKINS, 'skin')}</div>
      <div class="opt-row"><label class="l">Capelli</label><div class="choices">${HAIR_STYLES.map((n, i) => `<button type="button" data-f="hair" data-v="${i}" aria-pressed="${a.hair === i}">${n}</button>`).join('')}</div></div>
      <div class="opt-row"><label class="l">Colore capelli</label>${swatch(HAIR_COLORS, 'hairColor')}</div>
      <div class="opt-row"><label class="l">Maglia</label>${swatch(SHIRTS, 'shirt')}</div>
      <div class="opt-row"><label class="l">Pantaloni</label>${swatch(PANTS, 'pants')}</div>
      <div class="opt-row"><label class="l">Scarpe</label>${swatch(SHOES, 'shoes')}</div>
      <div class="opt-row"><label class="l">Fantasia</label>${choices(PATTERNS, 'pattern')}</div>
      <div class="opt-row"><label class="l">Cappello</label>${choices(HATS, 'hat')}</div>
      <div class="opt-row"><label class="l">Accessorio</label>${choices(ACCS, 'acc')}</div>
      <div class="opt-row"><label class="l">Mantello</label>${choices(CAPES, 'cape')}</div>
      <div class="opt-row"><label class="l">Pet</label><a class="btn small" href="#/pet">${sprite('gem', { size: 12 })} Collezione pet</a></div>
      <div class="opt-row"><label class="l">Sfondo</label>${choices(BACKGROUNDS, 'bg')}</div>
      <div class="opt-row"><label class="l">Effetto vittoria</label>${choices(EFFECTS, 'effect', ['coriandoli'])}</div>
      <div class="opt-row"><label class="l">Titolo</label><div class="choices">${titles.map(([id, n]) => `<button type="button" data-f="title" data-v="${id}" aria-pressed="${a.title === id}">${esc(n)}</button>`).join('')}</div></div>
      <a class="btn small" href="#/negozio">${sprite('bag', { size: 14 })} Negozio: altri oggetti</a>
    </div>
  </div>
  <h2>Statistiche</h2>
  <div class="statgrid">
    <div><b>${done.length}</b>livelli completati</div>
    <div><b>${bossesDefeated(s)}</b>boss sconfitti</div>
    <div><b>${totalPoints(s)}</b>punti totali</div>
    <div><b>${liveStreak(s)}</b>serie attuale</div>
    <div><b>${s.streak.best}</b>serie migliore</div>
    <div><b>${s.stats.reviewsDone || 0}</b>ripassi</div>
    <div><b>${Object.keys(s.pets?.owned || {}).length}</b>pet trovati</div>
  </div>
  <h2>Badge (${Object.keys(s.badges).length}/${BADGES.length})</h2>
  <div class="badges">${BADGES.map((b) => `<div class="badge ${s.badges[b.id] ? '' : 'locked'}">${sprite(b.icon, { size: 40 })}<b>${esc(b.name)}</b>${esc(b.desc)}</div>`).join('')}</div>`;
  const canvas = main.querySelector('canvas.avatar-big');
  let poseIdx = 0;
  drawAvatar(canvas, a, 6, { pose: POSES[0], wide: true });
  const petCv = main.querySelector('canvas.pet');
  if (!drawPet(petCv, a.pet, 5)) petCv.remove();
  main.querySelector('[data-pose]').addEventListener('click', () => {
    poseIdx = (poseIdx + 1) % POSES.length;
    drawAvatar(canvas, a, 6, { pose: POSES[poseIdx], wide: true });
    sfx('click');
  });
  main.querySelectorAll('[data-f]').forEach((b) =>
    b.addEventListener('click', () => {
      const f = b.dataset.f;
      const v = ['skin', 'hair', 'hairColor', 'shirt', 'pants', 'shoes'].includes(f) ? Number(b.dataset.v) : b.dataset.v;
      update((st) => (st.profile.avatar[f] = v));
      sfx('click');
      renderProfile(main);
    }),
  );
  main.querySelector('#pname').addEventListener('change', (e) => update((st) => (st.profile.name = e.target.value.trim().slice(0, 20) || 'Pixel')));
}
