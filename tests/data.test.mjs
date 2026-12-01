// Validazione dei contenuti come dati: pet, cosmetici, boss, mondi e livelli.
// Aggiungere un elemento non deve richiedere di toccare la logica: questi test controllano
// che ogni dato sia completo e coerente (id unici, rarità valide, disegni presenti, file esistenti).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { PETS, RARITY, DROP_TABLES, BOOSTS, CHESTS } from '../src/game/config.js';
import { SHOP, SHOP_CATEGORIES } from '../src/game/rules.js';
import { PET_HELPS } from '../src/engine/pet-help.js';
import { PET_ART, HATS, ACCS, PATTERNS, CAPES, BACKGROUNDS, EFFECTS } from '../src/art/avatar.js';
import { BOSS_DESIGNS, BOSS_TIERS } from '../src/art/bosses.js';
import { PAL } from '../src/art/sprites.js';
import { parseLesson, lintLesson } from '../src/engine/lesson-parser.js';

const unique = (arr) => new Set(arr).size === arr.length;

test('pet: id unici, rarità valide, disegno e abilità presenti', () => {
  assert.ok(unique(PETS.map((p) => p.id)));
  const PASSIVE = ['xpBonus', 'pointsBonus', 'shield', 'revive', 'streak'];
  for (const p of PETS) {
    assert.ok(RARITY[p.rarity], `${p.id}: rarità "${p.rarity}" sconosciuta`);
    assert.ok(PET_ART[p.id], `${p.id}: manca il disegno in src/art/avatar.js (PET_ART)`);
    assert.ok(p.name && p.desc, `${p.id}: servono nome e descrizione`);
    if (p.kind === 'help') {
      assert.ok(PET_HELPS[p.id], `${p.id}: manca l'aiuto in src/engine/pet-help.js (PET_HELPS)`);
      assert.ok(p.uses && ['level', 'fight'].includes(p.uses.per) && p.uses.n > 0, `${p.id}: "uses" non valido`);
    } else assert.ok(PASSIVE.some((k) => k in p), `${p.id}: un pet passivo deve avere uno tra ${PASSIVE.join(', ')}`);
  }
  for (const r of Object.keys(RARITY)) {
    assert.ok(PETS.some((p) => p.rarity === r), `nessun pet di rarità ${r}`);
    assert.ok(BOOSTS[r] && CHESTS.fragmentsPerDuplicate[r] && CHESTS.duplicatePoints[r], `rarità ${r}: mancano boost/frammenti/punti`);
  }
  for (const [d, t] of Object.entries(DROP_TABLES)) assert.deepEqual(Object.keys(t).sort(), Object.keys(RARITY).sort(), `tabella ${d}`);
});

test('cosmetici: id unici, categoria e rarità valide, disegno presente', () => {
  assert.ok(unique(SHOP.map((i) => i.id)));
  const ART = { hat: HATS, acc: ACCS, pattern: PATTERNS, cape: CAPES, bg: BACKGROUNDS, effect: EFFECTS };
  for (const it of SHOP) {
    assert.ok(SHOP_CATEGORIES[it.slot], `${it.id}: categoria "${it.slot}" sconosciuta`);
    if (it.slot !== 'title') {
      assert.ok(ART[it.slot]?.[it.id], `${it.id}: manca il disegno/nome in src/art/avatar.js`);
      assert.ok(RARITY[it.rarity], `${it.id}: rarità non valida`);
    }
    assert.ok(it.chestOnly ? it.price === null : Number.isFinite(it.price) && it.price >= 0, `${it.id}: prezzo non valido`);
  }
});

test('boss: un disegno per livello di ostilità, 20x18, solo colori conosciuti', () => {
  assert.equal(BOSS_DESIGNS.length, BOSS_TIERS.length);
  const ok = new Set(['.', 'c', 'C', ...Object.keys(PAL)]);
  for (const b of BOSS_DESIGNS) {
    assert.ok(b.name && b.taunt, `${b.id}: servono nome e frase`);
    assert.equal(b.rows.length, 18, `${b.id}: 18 righe`);
    for (const r of b.rows) {
      assert.equal(r.length, 20, `${b.id}: riga di ${r.length} colonne`);
      for (const ch of r) assert.ok(ok.has(ch), `${b.id}: colore "${ch}" sconosciuto`);
    }
  }
});

test('mondi e livelli: file esistenti e lezioni valide', () => {
  const root = path.resolve('content');
  const index = JSON.parse(fs.readFileSync(path.join(root, 'index.json'), 'utf8'));
  assert.ok(unique(index.worlds));
  let count = 0;
  for (const id of index.worlds) {
    const w = JSON.parse(fs.readFileSync(path.join(root, id, 'world.json'), 'utf8'));
    assert.ok(w.name && w.runtime, `${id}: servono name e runtime`);
    const sections = w.sections || [{ levels: w.levels, boss: w.boss }];
    for (const s of sections) {
      for (const f of [...s.levels, ...(s.boss ? [s.boss] : [])]) {
        const file = path.join(root, id, f);
        assert.ok(fs.existsSync(file), `${id}: manca ${f}`);
        const lesson = parseLesson(fs.readFileSync(file, 'utf8'), `${id}/${f}`);
        const problems = lintLesson(lesson);
        assert.deepEqual(problems, [], `${id}/${f}: ${problems.join('; ')}`);
        count++;
      }
    }
  }
  assert.ok(count >= 300, `livelli trovati: ${count}`);
});
