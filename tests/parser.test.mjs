import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { parseLesson, lintLesson, fillBlanks, countBlanks, shuffleLines, normalizeOutput } from '../src/engine/lesson-parser.js';
import { splitTestOutput, evaluate, comparePrediction } from '../src/engine/test-protocol.js';

const SAMPLE = `---
title: Prova
type: fill
---
# Spiegazione
Testo con un titolo finto:
\`\`\`python
# Esercizio (dentro il codice: non è una sezione)
\`\`\`
# Esercizio
Fai qualcosa
# Codice
\`\`\`python
x = ___
print(___)
\`\`\`
# Output atteso
\`\`\`
3
\`\`\`
# Suggerimenti
1. primo
2. secondo
# Soluzione
\`\`\`python
x = 3
print(x)
\`\`\`
`;

test('parser: sezioni, titoli dentro il codice, suggerimenti', () => {
  const l = parseLesson(SAMPLE);
  assert.equal(l.title, 'Prova');
  assert.equal(l.type, 'fill');
  assert.match(l.explanation, /# Esercizio \(dentro il codice/);
  assert.equal(l.task, 'Fai qualcosa');
  assert.equal(countBlanks(l.code), 2);
  assert.deepEqual(l.hints, ['primo', 'secondo']);
  assert.equal(l.expectedOutput, '3');
  assert.deepEqual(lintLesson(l), []);
  assert.equal(fillBlanks(l.code, ['3', 'x']), 'x = 3\nprint(x)');
});

test('shuffle: mai nell\'ordine originale e deterministico', () => {
  const lines = ['a', 'b', 'c', 'd'];
  const s1 = shuffleLines(lines, 42);
  assert.deepEqual(s1, shuffleLines(lines, 42));
  assert.notDeepEqual(s1, [0, 1, 2, 3]);
  assert.deepEqual([...s1].sort(), [0, 1, 2, 3]);
});

test('protocollo test: separa marcatori e output', () => {
  const r = splitTestOutput('ciao\n##TEST|OK|uno|\n##TEST|FAIL|due|atteso 1\\nottenuto 2');
  assert.equal(r.stdout, 'ciao');
  assert.equal(r.tests.length, 2);
  assert.equal(r.tests[1].message, 'atteso 1\nottenuto 2');
});

test('evaluate: output atteso e errori', () => {
  const l = { expectedOutput: 'Ciao' };
  assert.equal(evaluate(l, { stdout: 'Ciao  \n' }).passed, true);
  assert.equal(evaluate(l, { stdout: 'ciao' }).passed, false);
  assert.equal(evaluate(l, { stdout: 'Ciao', error: { message: 'x' } }).passed, false);
  assert.equal(evaluate({ expectedOutput: null }, { stdout: '' }).passed, false);
  assert.equal(evaluate({ expectedOutput: null }, { stdout: '' }, 'run').error, null);
  assert.equal(normalizeOutput('\na \nb\n\n'), 'a\nb');
  assert.ok(comparePrediction(' 12\n2 ', '12\n2\n'));
});

test('tutte le lezioni in content/ sono ben formate', () => {
  const root = path.resolve('content');
  const { worlds } = JSON.parse(fs.readFileSync(path.join(root, 'index.json'), 'utf8'));
  assert.equal(worlds.length, 16);
  for (const id of worlds) {
    const w = JSON.parse(fs.readFileSync(path.join(root, id, 'world.json'), 'utf8'));
    const sections = w.sections || [{ levels: w.levels, boss: w.boss }];
    for (const [i, sec] of sections.entries()) {
      assert.ok(sec.levels.length >= 5, `${id} sezione ${i + 1}: almeno 5 livelli`);
      assert.ok(sec.boss, `${id} sezione ${i + 1}: manca il boss`);
      for (const f of [...sec.levels, sec.boss]) {
        const l = parseLesson(fs.readFileSync(path.join(root, id, f), 'utf8'));
        assert.deepEqual(lintLesson(l), [], `${id}/${f}`);
        if (f === sec.boss) assert.equal(l.phases.length, 3, `${id}/${f}: il boss deve avere 3 vite`);
      }
    }
  }
});
