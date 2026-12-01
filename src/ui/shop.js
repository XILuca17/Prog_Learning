// Negozio: cosmetici per il personaggio divisi in categorie, pagati con i punti dei livelli.
// Alcuni oggetti si sbloccano sconfiggendo boss o salendo di livello.
import { getSave, update } from '../game/store.js';
import { SHOP, SHOP_CATEGORIES, RARITY, RARITIES, buyItem, checkBadges, lockedReason } from '../game/rules.js';
import { avatarCanvas, petCanvas, EFFECTS } from '../art/avatar.js';
import { sprite } from '../art/sprites.js';
import { esc } from './markdown.js';
import { sfx } from '../audio/sfx.js';
import { toast, confetti } from './shell.js';
import { loadWorlds } from '../engine/content.js';

let currentCat = 'hat';

function preview(item, avatar) {
  const box = document.createElement('div');
  box.className = `pv bg-${item.slot === 'bg' ? item.id : avatar.bg || 'nessuno'}`;
  if (item.slot === 'pet') {
    const p = petCanvas(item.id, 6);
    if (p) box.appendChild(p);
  } else if (item.slot === 'effect') {
    box.innerHTML = `<span class="effect-pv">${esc(EFFECTS[item.id] || '')}</span>`;
  } else if (item.slot === 'title') {
    box.innerHTML = `<span class="title-pv">«${esc(item.name)}»</span>`;
  } else {
    box.appendChild(avatarCanvas({ ...avatar, [item.slot]: item.id }, 5, 'avatar', { pose: 'up' }));
  }
  return box;
}

export function renderShop(main) {
  const s = getSave();
  const a = s.profile.avatar;
  const items = SHOP.filter((i) => i.slot === currentCat);
  main.innerHTML = `<h1>${sprite('bag', { size: 22 })} Negozio</h1>
    <p>Hai ${sprite('coin', { size: 16 })} <b>${s.wallet ?? 0}</b> punti. Li guadagni completando i livelli (più stelle = più punti), facendo ripassi e mantenendo la serie. Alcuni oggetti si sbloccano sconfiggendo i boss, altri si trovano solo nelle casse!</p>
    <details class="panel" style="padding:8px 12px"><summary>Casse dei boss</summary>
      <div class="drop-table">${RARITIES.map((r) => `<span><b style="color:${r.color}" class="rarity-tag">■ ${esc(r.name)}</b></span>`).join('')}</div>
      <p class="muted" style="margin:6px 0 0">La prima vittoria contro ogni boss dà due casse: una di <b>cosmetici</b> (un oggetto della sua rarità oppure un <b>boost di XP</b> a tempo, per esempio doppi XP per un'ora) e una di <b>pet</b>. Le probabilità sono nella pagina <a href="#/pet">Pet</a>.</p>
    </details>
    <div class="choices shop-tabs" role="tablist">${Object.entries(SHOP_CATEGORIES)
      .map(([k, v]) => `<button type="button" role="tab" data-cat="${k}" aria-selected="${k === currentCat}">${esc(v)}</button>`)
      .join('')}</div>
    <div class="shop" style="margin-top:14px">${items
      .map((it) => {
        const owned = s.profile.owned.includes(it.id) || (it.price === 0 && !lockedReason(s, it));
        const locked = lockedReason(s, it);
        const worn = a[it.slot] === it.id;
        let action;
        if (worn) action = `<span class="chip good">In uso</span>`;
        else if (owned) action = `<button class="btn small green" data-wear="${it.id}">Usa</button>`;
        else if (locked) action = `<span class="chip">🔒 ${esc(locked)}</span>`;
        else action = `<button class="btn small" data-buy="${it.id}" ${(s.wallet ?? 0) < it.price ? 'disabled' : ''}>${sprite('coin', { size: 12 })} ${it.price}</button>`;
        const rar = it.rarity && RARITY[it.rarity];
        const tag = rar ? `<span class="rarity-tag" style="color:${rar.color}">${esc(rar.name)}</span>` : '';
        return `<div class="panel item${locked && !owned ? ' locked-item' : ''}" data-id="${it.id}" ${rar ? `style="--rar:${rar.color}"` : ''}><div class="pv-slot"></div><b>${esc(it.name)}</b>${tag}${action}</div>`;
      })
      .join('')}</div>`;
  main.querySelectorAll('.item').forEach((el) => {
    const it = SHOP.find((x) => x.id === el.dataset.id);
    el.querySelector('.pv-slot').appendChild(preview(it, a));
  });
  main.querySelectorAll('[data-cat]').forEach((b) =>
    b.addEventListener('click', () => {
      currentCat = b.dataset.cat;
      sfx('click');
      renderShop(main);
    }),
  );
  main.querySelectorAll('[data-buy]').forEach((b) =>
    b.addEventListener('click', async () => {
      let res;
      update((st) => (res = buyItem(st, b.dataset.buy)));
      if (res.ok) {
        sfx('coin');
        update((st) => (st.profile.avatar[res.item.slot] = res.item.id));
        toast(`Hai comprato: <b>${esc(res.item.name)}</b>! Lo stai già indossando.`, { icon: 'bag' });
        if (res.item.slot === 'effect') confetti(res.item.id);
        const worlds = await loadWorlds();
        update((st) => checkBadges(st, worlds).forEach((bd) => toast(`Nuovo badge: <b>${esc(bd.name)}</b>`, { icon: bd.icon })));
      } else toast(esc(res.reason), { icon: 'coin' });
      renderShop(main);
    }),
  );
  main.querySelectorAll('[data-wear]').forEach((b) =>
    b.addEventListener('click', () => {
      const it = SHOP.find((x) => x.id === b.dataset.wear);
      update((st) => (st.profile.avatar[it.slot] = it.id));
      sfx('click');
      if (it.slot === 'effect') confetti(it.id);
      renderShop(main);
    }),
  );
}
