// Logica pura di PV, casse, pet e boost (nessun accesso al DOM: si testa con node --test).
import { PV, RARITY, DROP_TABLES, DIFFICULTIES, CHESTS, BOOSTS, PET, PETS } from './config.js';

// ---------- Difficoltà del boss ----------
/** Le sezioni di un mondo vanno da facile (la prima) a difficile (l'ultima), con il medio in mezzo. */
export function difficultyOf(sectionIndex = 0, sectionCount = 1) {
  if (sectionCount <= 1) return DIFFICULTIES[0];
  return DIFFICULTIES[Math.max(0, Math.min(2, Math.round((sectionIndex * 2) / (sectionCount - 1))))];
}

// ---------- Estrazione della rarità ----------
const ORDER = ['comune', 'raro', 'epico', 'leggendario'];

/** Estrae una rarità dalla tabella; con forceEpic esce solo Epico o Leggendario (stesse proporzioni tra loro). */
export function rollRarity(difficulty, rng = Math.random, { forceEpic = false } = {}) {
  const table = DROP_TABLES[difficulty] || DROP_TABLES.facile;
  const ids = forceEpic ? ['epico', 'leggendario'] : ORDER;
  const total = ids.reduce((t, id) => t + table[id], 0);
  let x = rng() * total;
  for (const id of ids) {
    if (x < table[id]) return id;
    x -= table[id];
  }
  return ids[ids.length - 1];
}

/** Rarità con la "garanzia": dopo CHESTS.pityAfter casse senza Epico/Leggendario la successiva è almeno Epica. */
function rollWithPity(save, type, difficulty, rng) {
  save.chestPity = save.chestPity || {};
  const dry = save.chestPity[type] || 0;
  const rarity = rollRarity(difficulty, rng, { forceEpic: dry >= CHESTS.pityAfter });
  save.chestPity[type] = rarity === 'epico' || rarity === 'leggendario' ? 0 : dry + 1;
  return rarity;
}

const pick = (arr, rng) => arr[Math.floor(rng() * arr.length) % arr.length];

// ---------- Cassa dei pet ----------
export function openPetChest(save, difficulty, rng = Math.random) {
  const rarity = rollWithPity(save, 'pet', difficulty, rng);
  const pet = pick(PETS.filter((p) => p.rarity === rarity), rng);
  save.pets = save.pets || { owned: {}, fragments: 0 };
  const duplicate = !!save.pets.owned[pet.id];
  let fragments = 0;
  if (duplicate) {
    fragments = CHESTS.fragmentsPerDuplicate[rarity];
    save.pets.owned[pet.id].fragments = (save.pets.owned[pet.id].fragments || 0) + fragments;
    save.pets.fragments = (save.pets.fragments || 0) + fragments;
  } else {
    save.pets.owned[pet.id] = { fragments: 0, since: Date.now() };
    // il primo pet trovato viene equipaggiato subito
    if (!save.profile.avatar.pet || save.profile.avatar.pet === 'nessuno') save.profile.avatar.pet = pet.id;
  }
  return { type: 'pet', rarity, pet: { id: pet.id, name: pet.name, desc: pet.desc }, duplicate, fragments };
}

// ---------- Cassa dei cosmetici ----------
/** shop = elenco dei cosmetici ({id, name, slot, rarity}); serve per non creare dipendenze circolari. */
export function openCosmeticChest(save, difficulty, shop, rng = Math.random, now = Date.now()) {
  const rarity = rollWithPity(save, 'cosmetic', difficulty, rng);
  const pool = shop.filter((it) => it.rarity === rarity && !save.profile.owned.includes(it.id));
  if (rng() < CHESTS.boostChance || !pool.length) {
    if (!pool.length && rng() < 0.5) {
      const points = CHESTS.duplicatePoints[rarity];
      save.wallet = (save.wallet || 0) + points;
      return { type: 'cosmetic', rarity, points };
    }
    const b = BOOSTS[rarity];
    addBoost(save, b.mult, b.minutes, now);
    return { type: 'cosmetic', rarity, boost: { ...b } };
  }
  const item = pick(pool, rng);
  save.profile.owned.push(item.id);
  return { type: 'cosmetic', rarity, item: { id: item.id, name: item.name, slot: item.slot } };
}

/** La PRIMA vittoria contro un boss dà una cassa di cosmetici e una di pet; rigiocarlo non dà nulla. */
export function claimBossChests(save, key, difficulty, shop, rng = Math.random, now = Date.now()) {
  save.chestsClaimed = save.chestsClaimed || {};
  if (save.chestsClaimed[key]) return [];
  save.chestsClaimed[key] = now;
  save.stats.chests = (save.stats.chests || 0) + 2;
  return [openCosmeticChest(save, difficulty, shop, rng, now), openPetChest(save, difficulty, rng)];
}

// ---------- Boost di esperienza ----------
export function addBoost(save, mult, minutes, now = Date.now()) {
  save.boosts = (save.boosts || []).filter((b) => b.until > now);
  save.boosts.push({ mult, until: now + minutes * 60000 });
}

/** Il boost attivo più forte (i boost non si sommano tra loro). */
export function activeBoost(save, now = Date.now()) {
  const list = (save.boosts || []).filter((b) => b.until > now);
  return list.sort((a, b) => b.mult - a.mult || b.until - a.until)[0] || null;
}

export function activePet(save) {
  const id = save.profile?.avatar?.pet;
  return id && save.pets?.owned?.[id] ? PET[id] : null;
}

export function xpMultiplier(save, now = Date.now()) {
  const pet = activePet(save);
  return (activeBoost(save, now)?.mult || 1) * (1 + (pet?.xpBonus || 0));
}

export function pointsMultiplier(save) {
  return 1 + (activePet(save)?.pointsBonus || 0);
}

// ---------- PV e danni ----------
/** Stato di una boss fight: PV pieni all'inizio di ogni fight, abilità "una volta per fight" ricaricate. */
export function newFight(key) {
  return { key, pv: PV.max, shieldUsed: false, reviveUsed: false, uses: {} };
}

/**
 * Applica il danno di una consegna sbagliata a uno stato con `pv` (fight o livello normale).
 * Restituisce cosa è successo: { damage, blocked, revived, ko, pv }.
 */
export function takeDamage(state, pet, inFight) {
  if (inFight && pet?.shield && !state.shieldUsed) {
    state.shieldUsed = true;
    return { damage: 0, blocked: true, revived: false, ko: false, pv: state.pv };
  }
  state.pv = Math.max(0, state.pv - PV.errorDamage);
  if (state.pv === 0 && inFight && pet?.revive && !state.reviveUsed) {
    state.reviveUsed = true;
    state.pv = pet.revive;
    return { damage: PV.errorDamage, blocked: false, revived: true, ko: false, pv: state.pv };
  }
  return { damage: PV.errorDamage, blocked: false, revived: false, ko: state.pv === 0, pv: state.pv };
}

/** Draghetto: dopo `streak` consegne di fila corrette al primo tentativo ridà PV (max PV.max). */
export function registerSubmit(save, state, correct, firstTry) {
  const pet = activePet(save);
  save.cleanStreak = correct && firstTry ? (save.cleanStreak || 0) + 1 : 0;
  if (pet?.streak && save.cleanStreak >= pet.streak) {
    save.cleanStreak = 0;
    const before = state.pv;
    state.pv = Math.min(PV.max, state.pv + pet.heal);
    return state.pv - before;
  }
  return 0;
}

// ---------- Usi delle abilità ----------
/** Usi rimasti dell'abilità del pet: per livello (salvati per chiave) o per fight. */
export function usesLeft(save, key, fight) {
  const pet = activePet(save);
  if (!pet?.uses) return 0;
  const used = pet.uses.per === 'fight' && fight ? fight.uses?.[pet.id] || 0 : save.petUses?.[key]?.[pet.id] || 0;
  return Math.max(0, pet.uses.n - used);
}

export function consumeUse(save, key, fight) {
  const pet = activePet(save);
  if (!pet?.uses || usesLeft(save, key, fight) <= 0) return false;
  if (pet.uses.per === 'fight' && fight) fight.uses[pet.id] = (fight.uses[pet.id] || 0) + 1;
  else {
    save.petUses = save.petUses || {};
    save.petUses[key] = { ...(save.petUses[key] || {}), [pet.id]: (save.petUses[key]?.[pet.id] || 0) + 1 };
  }
  return true;
}

export { RARITY };
