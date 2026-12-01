// Collezione dei pet: tutti i pet del gioco (quelli non ancora trovati appaiono come sagome),
// i frammenti dei doppioni e la scelta del pet attivo. Si cambia pet solo fuori dalle boss fight.
import { getSave, update } from '../game/store.js';
import { PETS, RARITY, RARITIES, DROP_TABLES, DIFFICULTIES, DIFFICULTY_NAMES, CHESTS } from '../game/config.js';
import { activePet } from '../game/pets.js';
import { petCanvas } from '../art/avatar.js';
import { esc } from './markdown.js';
import { sfx } from '../audio/sfx.js';
import { toast, confirmBox } from './shell.js';
import { sprite } from '../art/sprites.js';

const pct = (n) => String(n).replace('.', ',');

export function renderCollection(main) {
  const s = getSave();
  const owned = s.pets?.owned || {};
  const current = activePet(s);
  const found = PETS.filter((p) => owned[p.id]).length;
  const fight = s.fight;
  main.innerHTML = `<h1>${sprite('gem', { size: 22 })} Pet</h1>
    <p>I pet si trovano nella <b>cassa dei pet</b> che ogni boss lascia la prima volta che lo sconfiggi. Puoi portarne <b>uno solo</b> alla volta: funziona solo l'abilità del pet equipaggiato. I doppioni diventano <b>frammenti</b> (serviranno per potenziare i pet).</p>
    <p class="chip">Trovati ${found}/${PETS.length} · ${sprite('gem', { size: 12 })} frammenti ${s.pets?.fragments || 0}${current ? ` · attivo: <b>${esc(current.name)}</b>` : ''}</p>
    ${fight ? `<aside class="tip">Hai una <b>boss fight in corso</b>: il pet si può cambiare solo fuori dalle fight. Finiscila oppure <button class="btn small ghost" data-act="surrender">arrenditi</button> (il boss torna con tutti i PV).</aside>` : ''}
    ${RARITIES.map((r) => {
      const list = PETS.filter((p) => p.rarity === r.id);
      return `<h2 class="rar-head" style="color:${r.color}">■ ${esc(r.name)}</h2>
      <div class="pet-grid">${list
        .map((p) => {
          const o = owned[p.id];
          const active = current?.id === p.id;
          const action = !o ? '<span class="chip">Da trovare</span>' : active ? '<span class="chip good">Equipaggiato</span>' : `<button class="btn small green" data-equip="${p.id}" ${fight ? 'disabled' : ''}>Equipaggia</button>`;
          return `<div class="panel pet-card${o ? '' : ' missing'}${active ? ' active' : ''}" style="--rar:${r.color}">
            <div class="pet-pv" data-pet="${p.id}"></div>
            <b>${o ? esc(p.name) : '???'}</b>
            <p class="muted">${esc(p.desc)}</p>
            ${o && o.fragments ? `<span class="chip">${sprite('gem', { size: 10 })} ${o.fragments} frammenti</span>` : ''}
            ${action}
          </div>`;
        })
        .join('')}</div>`;
    }).join('')}
    ${current ? '<p><button class="btn small ghost" data-act="unequip">Togli il pet</button></p>' : ''}
    <details class="panel" style="padding:8px 12px;margin-top:16px"><summary>Probabilità delle casse</summary>
      <table class="drop-tbl"><tr><th>Boss</th>${RARITIES.map((r) => `<th style="color:${r.color}">${esc(r.name)}</th>`).join('')}</tr>
      ${DIFFICULTIES.map((d) => `<tr><td>${DIFFICULTY_NAMES[d]}</td>${RARITIES.map((r) => `<td>${pct(DROP_TABLES[d][r.id])}%</td>`).join('')}</tr>`).join('')}</table>
      <p class="muted">In ogni mondo il primo boss è facile, quelli centrali medi e l'ultimo difficile. Dopo ${CHESTS.pityAfter} casse di fila senza Epico o Leggendario, la successiva è almeno Epica. Ogni boss dà le casse solo alla prima vittoria.</p>
    </details>`;
  main.querySelectorAll('.pet-pv').forEach((el) => {
    const c = petCanvas(el.dataset.pet, 6, 'pet');
    if (c) el.appendChild(c);
  });
  main.querySelectorAll('[data-equip]').forEach((b) =>
    b.addEventListener('click', () => {
      if (getSave().fight) return toast('Non puoi cambiare pet durante una boss fight.', { icon: 'lock' });
      const p = PETS.find((x) => x.id === b.dataset.equip);
      update((st) => (st.profile.avatar.pet = p.id));
      sfx('coin');
      toast(`<b>${esc(p.name)}</b> ora viaggia con te!`, { icon: 'gem' });
      renderCollection(main);
    }),
  );
  main.querySelector('[data-act="unequip"]')?.addEventListener('click', () => {
    if (getSave().fight) return toast('Non puoi cambiare pet durante una boss fight.', { icon: 'lock' });
    update((st) => (st.profile.avatar.pet = 'nessuno'));
    renderCollection(main);
  });
  main.querySelector('[data-act="surrender"]')?.addEventListener('click', async () => {
    if (!(await confirmBox('Arrenderti? La boss fight finisce e la prossima volta il boss avrà di nuovo tutti i PV.', { ok: 'Mi arrendo' }))) return;
    update((st) => {
      if (st.fight && st.bossProgress) delete st.bossProgress[st.fight.key];
      st.fight = null;
    });
    renderCollection(main);
  });
}

export { RARITY };
