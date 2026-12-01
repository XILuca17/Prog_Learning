import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  newSave, loseHeart, refreshHearts, HEART_REGEN_MS, touchStreak, liveStreak, scheduleMistake, reviewSuccess,
  dueReviews, completeLevel, buyItem, checkBadges, migrateSave, validateImport, playerLevel, RARITIES,
} from '../src/game/rules.js';

const DAY = 86400000;
const T0 = new Date(2026, 10, 30, 12).getTime();

test('cuori: si perdono e si rigenerano', () => {
  const s = newSave(T0);
  loseHeart(s, T0);
  loseHeart(s, T0);
  assert.equal(s.hearts.count, 3);
  refreshHearts(s, T0 + HEART_REGEN_MS + 1000);
  assert.equal(s.hearts.count, 4);
  refreshHearts(s, T0 + 10 * HEART_REGEN_MS);
  assert.equal(s.hearts.count, 5);
});

test('serie giornaliera', () => {
  const s = newSave(T0);
  touchStreak(s, T0);
  touchStreak(s, T0 + 1000);
  assert.equal(s.streak.current, 1);
  touchStreak(s, T0 + DAY);
  assert.equal(s.streak.current, 2);
  assert.equal(liveStreak(s, T0 + 3 * DAY), 0);
  touchStreak(s, T0 + 4 * DAY);
  assert.equal(s.streak.current, 1);
  assert.equal(s.streak.best, 2);
});

test('ripasso Leitner', () => {
  const s = newSave(T0);
  scheduleMistake(s, 'python/3', T0);
  assert.equal(dueReviews(s, T0).length, 0);
  assert.equal(dueReviews(s, T0 + DAY).length, 1);
  for (let i = 0; i < 4; i++) assert.equal(reviewSuccess(s, 'python/3', T0), 'scheduled');
  assert.equal(reviewSuccess(s, 'python/3', T0), 'mastered');
  assert.equal(s.review['python/3'], undefined);
});

test('ricompense, negozio e badge', () => {
  const s = newSave(T0);
  const r = completeLevel(s, { key: 'python/1', type: 'code', baseXp: 20, attempts: 1, hintsUsed: 0, solutionSeen: false }, T0);
  assert.equal(r.stars, 3);
  assert.equal(s.xp, 30);
  const again = completeLevel(s, { key: 'python/1', type: 'code', baseXp: 20, attempts: 1, hintsUsed: 0, solutionSeen: false }, T0);
  assert.equal(again.xp, 2);
  const seen = completeLevel(s, { key: 'python/2', type: 'code', baseXp: 20, attempts: 5, hintsUsed: 2, solutionSeen: true }, T0);
  assert.equal(seen.earned, 50);
  assert.equal(seen.stars, 1);
  s.wallet = 1000;
  assert.equal(buyItem(s, 'berretto').ok, true);
  assert.equal(buyItem(s, 'berretto').ok, false);
  assert.equal(buyItem(s, 'corona').ok, false);
  const b = checkBadges(s, [], T0).map((x) => x.id);
  assert.ok(b.includes('primo-passo'));
  assert.equal(playerLevel(0), 1);
});

test('casse del boss', () => {
  const s = newSave(T0);
  let i = 0;
  const seq = [0.1, 0.0, 0.5, 0.0, 0.995, 0.0];
  const r = completeLevel(s, { key: 'python/6', type: 'boss', baseXp: 50, attempts: 1, hintsUsed: 0, solutionSeen: false }, T0, () => seq[i++ % seq.length]);
  assert.equal(r.chests.length, 3);
  assert.deepEqual(r.chests.map((c) => c.rarity), ['comune', 'noncomune', 'unico']);
  assert.ok(r.chests.every((c) => c.item && s.profile.owned.includes(c.item.id)));
  const again = completeLevel(s, { key: 'python/6', type: 'boss', baseXp: 50, attempts: 1, hintsUsed: 0, solutionSeen: false }, T0);
  assert.equal(again.chests.length, 0);
  let tot = 0; for (const x of RARITIES) tot += x.chance;
  assert.equal(tot, 100);
  const m = migrateSave({ coins: 7, levels: { 'a/1': { done: true, points: 300 } } });
  assert.equal(m.wallet, 370);
});

test('import/export: validazione e migrazione', () => {
  assert.ok(validateImport({}));
  assert.ok(validateImport({ app: 'altro', save: {} }));
  assert.equal(validateImport({ app: 'pixelcode', save: newSave() }), null);
  const m = migrateSave({ xp: 5, levels: { 'a/1': { done: true } } });
  assert.equal(m.xp, 5);
  assert.equal(m.hearts.count, 5);
  assert.ok(m.settings.sound);
});
