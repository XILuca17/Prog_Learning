// Test di PV/danni, casse/drop e salvataggi (versione 2).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { PV, PETS, PET, DROP_TABLES, CHESTS, RARITIES } from '../src/game/config.js';
import {
  difficultyOf, rollRarity, openPetChest, openCosmeticChest, claimBossChests, newFight, takeDamage, registerSubmit,
  xpMultiplier, pointsMultiplier, activeBoost, addBoost, usesLeft, consumeUse,
} from '../src/game/pets.js';
import { newSave, migrateSave, validateImport, completeLevel, SHOP, SAVE_VERSION } from '../src/game/rules.js';
import { bugHelp, unicornoHelp, gattoHelp, parseExpectation, firstDifference, volpeHelp, gufoHelp } from '../src/engine/pet-help.js';
import { SYNTAX_LANGUAGES } from '../src/engine/syntax-cards.js';

const T0 = new Date(2026, 11, 1, 12).getTime();

/** Generatore pseudo-casuale riproducibile (mulberry32). */
function seeded(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const withPet = (id) => {
  const s = newSave(T0);
  s.pets.owned[id] = { fragments: 0 };
  s.profile.avatar.pet = id;
  return s;
};

// ---------- Danni e PV ----------
test('danni: ogni errore toglie 25 PV, a 0 è K.O.', () => {
  const f = newFight('python/6');
  assert.equal(f.pv, PV.max);
  for (let i = 1; i <= 3; i++) assert.equal(takeDamage(f, null, true).pv, PV.max - i * PV.errorDamage);
  const last = takeDamage(f, null, true);
  assert.equal(last.pv, 0);
  assert.equal(last.ko, true);
  assert.equal(newFight('python/6').pv, PV.max, 'una nuova fight riparte con PV pieni');
});

test('Golem annulla solo il primo danno della fight', () => {
  const f = newFight('x');
  const golem = PET.golem;
  const a = takeDamage(f, golem, true);
  assert.equal(a.blocked, true);
  assert.equal(f.pv, 100);
  assert.equal(takeDamage(f, golem, true).pv, 75);
  // fuori dalle boss fight lo scudo non vale
  const lvl = { pv: 100 };
  assert.equal(takeDamage(lvl, golem, false).pv, 75);
});

test('Fenice rianima a 25 PV una sola volta per fight', () => {
  const f = newFight('x');
  f.pv = 25;
  const r = takeDamage(f, PET.fenice, true);
  assert.equal(r.revived, true);
  assert.equal(r.ko, false);
  assert.equal(f.pv, 25);
  const r2 = takeDamage(f, PET.fenice, true);
  assert.equal(r2.ko, true);
  assert.equal(newFight('x').reviveUsed, false);
});

test('Draghetto: 3 consegne corrette al primo tentativo ridanno 25 PV (max 100)', () => {
  const s = withPet('draghetto');
  const f = newFight('x');
  f.pv = 50;
  assert.equal(registerSubmit(s, f, true, true), 0);
  assert.equal(registerSubmit(s, f, true, true), 0);
  assert.equal(registerSubmit(s, f, true, true), 25);
  assert.equal(f.pv, 75);
  f.pv = 90;
  registerSubmit(s, f, true, true);
  registerSubmit(s, f, false, true); // un errore azzera la serie
  registerSubmit(s, f, true, true);
  registerSubmit(s, f, true, true);
  assert.equal(registerSubmit(s, f, true, true), 10, 'non supera 100');
  assert.equal(f.pv, 100);
  const senza = newSave(T0);
  const g = { pv: 50 };
  for (let i = 0; i < 3; i++) registerSubmit(senza, g, true, true);
  assert.equal(g.pv, 50, 'senza Draghetto nessuna cura');
});

test('bonus passivi: solo il pet equipaggiato conta', () => {
  const s = withPet('polpo');
  s.pets.owned.scoiattolo = { fragments: 0 }; // posseduto ma non equipaggiato
  assert.equal(xpMultiplier(s, T0), 1.2);
  assert.equal(pointsMultiplier(s), 1);
  s.profile.avatar.pet = 'scoiattolo';
  assert.equal(pointsMultiplier(s), 1.1);
  addBoost(s, 2, 60, T0);
  assert.equal(xpMultiplier(s, T0), 2);
  assert.equal(activeBoost(s, T0 + 61 * 60000), null, 'il boost scade');
});

test('usi delle abilità: 1 per livello, ricaricati al completamento', () => {
  const s = withPet('bug');
  assert.equal(usesLeft(s, 'py/2', null), 1);
  assert.equal(consumeUse(s, 'py/2', null), true);
  assert.equal(usesLeft(s, 'py/2', null), 0);
  assert.equal(consumeUse(s, 'py/2', null), false);
  assert.equal(usesLeft(s, 'py/3', null), 1, 'ogni livello ha i suoi usi');
  completeLevel(s, { key: 'py/2', type: 'code', baseXp: 10, attempts: 1, hintsUsed: 0, solutionSeen: false }, T0);
  assert.equal(usesLeft(s, 'py/2', null), 1);
  const u = withPet('unicorno');
  const f = newFight('py/6');
  consumeUse(u, 'py/6', f);
  assert.equal(usesLeft(u, 'py/6', f), 0);
  assert.equal(usesLeft(u, 'py/6', newFight('py/6')), 1, 'Unicorno: 1 volta per fight');
});

// ---------- Drop ----------
test('difficoltà del boss in base alla sezione', () => {
  assert.deepEqual([0, 1, 2, 3].map((i) => difficultyOf(i, 4)), ['facile', 'medio', 'medio', 'difficile']);
  assert.deepEqual([0, 1, 2, 3, 4, 5].map((i) => difficultyOf(i, 6)), ['facile', 'facile', 'medio', 'medio', 'difficile', 'difficile']);
});

test('le tabelle di drop sommano a 100', () => {
  for (const t of Object.values(DROP_TABLES)) assert.ok(Math.abs(Object.values(t).reduce((a, b) => a + b, 0) - 100) < 1e-9);
});

test('drop: le frequenze rispettano le probabilità', () => {
  const N = 100000;
  for (const [diff, table] of Object.entries(DROP_TABLES)) {
    const rng = seeded(42);
    const count = Object.fromEntries(RARITIES.map((r) => [r.id, 0]));
    for (let i = 0; i < N; i++) count[rollRarity(diff, rng)]++;
    for (const r of RARITIES) {
      const got = (count[r.id] / N) * 100;
      assert.ok(Math.abs(got - table[r.id]) < 0.6, `${diff}/${r.id}: atteso ${table[r.id]}%, ottenuto ${got.toFixed(2)}%`);
    }
  }
});

test('garanzia: dopo 5 casse senza Epico/Leggendario la sesta è almeno Epica', () => {
  const s = newSave(T0);
  const sempreComune = () => 0; // estrae sempre la prima rarità (Comune)
  for (let i = 0; i < CHESTS.pityAfter; i++) assert.equal(openPetChest(s, 'facile', sempreComune).rarity, 'comune');
  const sesta = openPetChest(s, 'facile', sempreComune);
  assert.ok(['epico', 'leggendario'].includes(sesta.rarity));
  assert.equal(s.chestPity.pet, 0, 'il contatore si azzera');
});

test('cassa solo alla prima vittoria contro un boss', () => {
  const s = newSave(T0);
  const rng = seeded(7);
  const r = completeLevel(s, { key: 'go/6', type: 'boss', baseXp: 50, attempts: 1, hintsUsed: 0, solutionSeen: false, difficulty: 'facile' }, T0, rng);
  assert.equal(r.chests.length, 2);
  assert.deepEqual(r.chests.map((c) => c.type), ['cosmetic', 'pet']);
  assert.equal(Object.keys(s.pets.owned).length, 1);
  assert.equal(s.profile.avatar.pet, r.chests[1].pet.id, 'il primo pet viene equipaggiato');
  const again = completeLevel(s, { key: 'go/6', type: 'boss', baseXp: 50, attempts: 1, hintsUsed: 0, solutionSeen: false, difficulty: 'facile' }, T0, rng);
  assert.equal(again.chests.length, 0);
  assert.equal(claimBossChests(s, 'go/6', 'facile', SHOP, rng).length, 0);
});

test('doppioni dei pet diventano frammenti', () => {
  const s = newSave(T0);
  const first = openPetChest(s, 'facile', () => 0);
  const dup = openPetChest(s, 'facile', () => 0);
  assert.equal(first.pet.id, dup.pet.id);
  assert.equal(dup.duplicate, true);
  assert.equal(dup.fragments, CHESTS.fragmentsPerDuplicate.comune);
  assert.equal(s.pets.owned[first.pet.id].fragments, CHESTS.fragmentsPerDuplicate.comune);
  assert.equal(s.pets.fragments, CHESTS.fragmentsPerDuplicate.comune);
});

test('cassa dei cosmetici: oggetto o boost di XP', () => {
  const s = newSave(T0);
  const item = openCosmeticChest(s, 'facile', SHOP, () => 0.9, T0); // 0.9 > boostChance → oggetto
  assert.ok(item.item && s.profile.owned.includes(item.item.id));
  const boost = openCosmeticChest(s, 'facile', SHOP, () => 0.1, T0); // 0.1 < boostChance → boost
  assert.ok(boost.boost);
  assert.ok(activeBoost(s, T0).mult > 1);
});

test('ogni rarità ha almeno un pet', () => {
  for (const r of RARITIES) assert.ok(PETS.some((p) => p.rarity === r.id), r.id);
});

// ---------- Salvataggi ----------
test('salvataggi: i vecchi profili (v1) ripartono da zero', () => {
  const old = { version: 1, xp: 999, coins: 50, hearts: { count: 2 }, levels: { 'python/1': { done: true } } };
  const m = migrateSave(old, T0);
  assert.equal(m.xp, 0);
  assert.deepEqual(m.levels, {});
  assert.equal(m.version, SAVE_VERSION);
  assert.equal(m.hearts, undefined);
  assert.ok(validateImport({ app: 'pixelcode', save: old }), 'un export vecchio viene rifiutato');
});

test('salvataggi: export/import v2 conserva pet, frammenti, fight e boost', () => {
  const s = withPet('fenice');
  s.pets.fragments = 30;
  s.fight = newFight('rust/6');
  s.fight.pv = 50;
  addBoost(s, 2, 60, T0);
  s.chestsClaimed['go/6'] = T0;
  const json = JSON.parse(JSON.stringify({ app: 'pixelcode', save: s }));
  assert.equal(validateImport(json), null);
  const m = migrateSave(json.save, T0);
  assert.equal(m.profile.avatar.pet, 'fenice');
  assert.equal(m.pets.fragments, 30);
  assert.equal(m.fight.pv, 50);
  assert.equal(m.boosts.length, 1);
  assert.ok(m.chestsClaimed['go/6']);
  assert.equal(migrateSave(json.save, T0 + 2 * 3600000).boosts.length, 0, 'i boost scaduti spariscono');
});

// ---------- Aiuti dei pet (mai la soluzione) ----------
test('aiuti: Bug trova la riga, Unicorno trova la divergenza', () => {
  assert.equal(bugHelp({ compileError: { line: 4, message: 'x' }, tests: [] }).line, 4);
  assert.equal(bugHelp({ error: null, tests: [{ ok: false }] }).ok, false);
  assert.deepEqual(parseExpectation("atteso 'drago', ottenuto 'dargo'"), { expected: "'drago'", got: "'dargo'" });
  assert.equal(firstDifference('drago', 'dargo').index, 1);
  const v = { tests: [{ name: 't', ok: false, message: 'atteso [1, 2, 3], ottenuto [1, 2, 4]' }] };
  const u = unicornoHelp(v);
  assert.equal(u.ok, true);
  assert.match(u.html, /primi 7 caratteri/);
  assert.match(gattoHelp('python', { tests: [{ name: 'somma', ok: false, message: 'atteso 10, ottenuto 9' }] }).html, /di <b>uno<\/b>/);
});

test('aiuti: Volpe ha schede per tutti i 16 linguaggi, Gufo usa la spiegazione', () => {
  assert.equal(SYNTAX_LANGUAGES.length, 16);
  const lesson = { title: 'Cicli for', explanation: 'Il **ciclo for** ripete con `range`.', code: '' };
  assert.match(volpeHelp('python', lesson).html, /cicli/);
  assert.match(gufoHelp(lesson).html, /ciclo for/);
});
