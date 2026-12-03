import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  newSave, touchStreak, liveStreak, scheduleMistake, reviewSuccess,
  dueReviews, completeLevel, buyItem, checkBadges, playerLevel, migrateSave,
} from '../src/game/rules.js';

const DAY = 86400000;
const T0 = new Date(2026, 10, 30, 12).getTime();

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


test('mondo SQL riscritto: i vecchi progressi SQL si azzerano, gli altri restano', () => {
  const old = newSave(T0);
  delete old.contentVersions;
  old.levels['sql/3'] = { done: true };
  old.levels['mondo-finto/3'] = { done: true };
  old.drafts['sql/3'] = 'SELECT 1';
  const m = migrateSave(JSON.parse(JSON.stringify(old)), T0);
  assert.equal(m.levels['sql/3'], undefined);
  assert.equal(m.drafts['sql/3'], undefined);
  assert.ok(m.levels['mondo-finto/3']);
  m.levels['sql/1'] = { done: true };
  assert.ok(migrateSave(JSON.parse(JSON.stringify(m)), T0).levels['sql/1'], 'la seconda volta non azzera');
});
