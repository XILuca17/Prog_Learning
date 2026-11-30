// Negozio: accessori per il personaggio, pagati con le monete guadagnate.
import { getSave, update } from '../game/store.js';
import { SHOP, buyItem, checkBadges } from '../game/rules.js';
import { avatarCanvas } from '../art/avatar.js';
import { sprite } from '../art/sprites.js';
import { esc } from './markdown.js';
import { sfx } from '../audio/sfx.js';
import { toast } from './shell.js';
import { loadWorlds } from '../engine/content.js';

export function renderShop(main) {
  const s = getSave();
  main.innerHTML = `<h1>${sprite('bag', { size: 22 })} Negozio</h1>
    <p>Hai ${sprite('coin', { size: 16 })} <b>${s.coins}</b> monete. Le monete si guadagnano completando livelli, boss, ripassi e mantenendo la serie.</p>
    <div class="shop">${SHOP.map((it) => {
      const owned = s.profile.owned.includes(it.id);
      return `<div class="panel item" data-id="${it.id}"><div class="pv"></div><b>${esc(it.name)}</b>
        ${owned ? `<button class="btn small green" data-wear="${it.id}">Indossa</button>` : `<button class="btn small" data-buy="${it.id}" ${s.coins < it.price ? 'disabled' : ''}>${sprite('coin', { size: 12 })} ${it.price}</button>`}
      </div>`;
    }).join('')}</div>`;
  main.querySelectorAll('.item').forEach((el) => {
    const it = SHOP.find((x) => x.id === el.dataset.id);
    const a = { ...s.profile.avatar, [it.slot]: it.id };
    el.querySelector('.pv').appendChild(avatarCanvas(a, 5));
  });
  main.querySelectorAll('[data-buy]').forEach((b) =>
    b.addEventListener('click', async () => {
      let res;
      update((st) => (res = buyItem(st, b.dataset.buy)));
      if (res.ok) {
        sfx('coin');
        toast(`Hai comprato: <b>${esc(res.item.name)}</b>!`, { icon: 'bag' });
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
      toast(`Indossi: <b>${esc(it.name)}</b>`, { icon: 'star' });
    }),
  );
}
