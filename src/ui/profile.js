// Profilo: personaggio personalizzabile, statistiche e badge.
import { getSave, update } from '../game/store.js';
import { BADGES, playerLevel, xpForLevel, liveStreak } from '../game/rules.js';
import { drawAvatar, SKINS, HAIR_COLORS, SHIRTS, HAIR_STYLES, HATS, ACCS } from '../art/avatar.js';
import { sprite } from '../art/sprites.js';
import { esc } from './markdown.js';
import { sfx } from '../audio/sfx.js';

export function renderProfile(main) {
  const s = getSave();
  const a = s.profile.avatar;
  const lvl = playerLevel(s.xp);
  const done = Object.values(s.levels).filter((l) => l.done);
  const swatch = (arr, field) =>
    `<div class="swatches">${arr.map((c, i) => `<button type="button" style="background:${c}" aria-label="Colore ${i + 1}" aria-pressed="${a[field] === i}" data-f="${field}" data-v="${i}"></button>`).join('')}</div>`;
  const choices = (obj, field, ownedCheck) =>
    `<div class="choices">${Object.entries(obj)
      .map(([id, name]) => {
        const owned = !ownedCheck || id === 'nessuno' || s.profile.owned.includes(id);
        return `<button type="button" data-f="${field}" data-v="${id}" aria-pressed="${a[field] === id}" ${owned ? '' : 'disabled title="Compralo nel negozio"'}>${esc(name)}${owned ? '' : ' 🔒'}</button>`;
      })
      .join('')}</div>`;
  main.innerHTML = `<h1>Profilo</h1>
  <div class="profile-grid">
    <div class="panel avatar-stage">
      <canvas width="96" height="108"></canvas>
      <label class="pixel" for="pname" style="font-size:9px">Nome</label>
      <input id="pname" type="text" maxlength="20" value="${esc(s.profile.name)}" style="font-family:var(--font-mono);font-size:15px;background:var(--code-bg);color:var(--fg);border:2px solid var(--line);padding:8px;width:100%;text-align:center">
      <div class="chip">LV ${lvl} · ${s.xp}/${xpForLevel(lvl + 1)} XP</div>
    </div>
    <div class="panel">
      <div class="opt-row"><label class="l">Pelle</label>${swatch(SKINS, 'skin')}</div>
      <div class="opt-row"><label class="l">Capelli</label><div class="choices">${HAIR_STYLES.map((n, i) => `<button type="button" data-f="hair" data-v="${i}" aria-pressed="${a.hair === i}">${n}</button>`).join('')}</div></div>
      <div class="opt-row"><label class="l">Colore capelli</label>${swatch(HAIR_COLORS, 'hairColor')}</div>
      <div class="opt-row"><label class="l">Maglia</label>${swatch(SHIRTS, 'shirt')}</div>
      <div class="opt-row"><label class="l">Cappello</label>${choices(HATS, 'hat', true)}</div>
      <div class="opt-row"><label class="l">Accessorio</label>${choices(ACCS, 'acc', true)}</div>
      <a class="btn small" href="#/negozio">${sprite('bag', { size: 14 })} Negozio</a>
    </div>
  </div>
  <h2>Statistiche</h2>
  <div class="statgrid">
    <div><b>${done.length}</b>livelli completati</div>
    <div><b>${done.filter((l) => l.type === 'boss').length}</b>boss sconfitti</div>
    <div><b>${liveStreak(s)}</b>serie attuale</div>
    <div><b>${s.streak.best}</b>serie migliore</div>
    <div><b>${s.stats.checks}</b>verifiche</div>
    <div><b>${s.stats.reviewsDone || 0}</b>ripassi</div>
  </div>
  <h2>Badge (${Object.keys(s.badges).length}/${BADGES.length})</h2>
  <div class="badges">${BADGES.map((b) => `<div class="badge ${s.badges[b.id] ? '' : 'locked'}">${sprite(b.icon, { size: 40 })}<b>${esc(b.name)}</b>${esc(b.desc)}</div>`).join('')}</div>`;
  const canvas = main.querySelector('canvas');
  drawAvatar(canvas, a, 6);
  main.querySelectorAll('[data-f]').forEach((b) =>
    b.addEventListener('click', () => {
      const f = b.dataset.f;
      const v = ['hat', 'acc'].includes(f) ? b.dataset.v : Number(b.dataset.v);
      update((st) => (st.profile.avatar[f] = v));
      sfx('click');
      renderProfile(main);
    }),
  );
  main.querySelector('#pname').addEventListener('change', (e) => update((st) => (st.profile.name = e.target.value.trim().slice(0, 20) || 'Pixel')));
}
