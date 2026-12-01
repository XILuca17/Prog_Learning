import { test } from 'node:test';
import assert from 'node:assert/strict';
import { parseAsciiTables, compareTables, normCell, queryIsOrdered, cleanGrid } from '../src/engine/table-compare.js';

const OUT = `+-----------+--------+
| classe    | totale |
+-----------+--------+
| maga      | 500    |
| guerriero | 100    |
+-----------+--------+
(2 righe)`;

test('legge la tabella stampata da SQLite', () => {
  const [t] = parseAsciiTables(OUT);
  assert.deepEqual(t.columns, ['classe', 'totale']);
  assert.deepEqual(t.rows, [['maga', '500'], ['guerriero', '100']]);
});

test('confronto elastico: maiuscole, spazi, numeri, righe/colonne vuote', () => {
  const [t] = parseAsciiTables(OUT);
  const grid = { columns: ['Classe ', 'TOTALE', ''], rows: [['  Maga', '500.0', ''], ['guerriero', '100', ''], ['', '', '']] };
  assert.equal(compareTables(grid, t).ok, true);
  assert.equal(normCell('NULL'), normCell(''));
  assert.equal(normCell('3,5'), normCell('3.50'));
});

test('ordine: conta solo se la query ha ORDER BY', () => {
  const [t] = parseAsciiTables(OUT);
  const swapped = { columns: ['classe', 'totale'], rows: [['guerriero', '100'], ['maga', '500']] };
  const r = compareTables(swapped, t, { ordered: true });
  assert.equal(r.ok, false);
  assert.match(r.reason, /ordine/);
  assert.equal(compareTables(swapped, t, { ordered: false }).ok, true);
  assert.equal(queryIsOrdered('SELECT a FROM t ORDER BY a;'), true);
  assert.equal(queryIsOrdered('SELECT a, RANK() OVER (ORDER BY a) FROM t;'), false);
  assert.equal(queryIsOrdered('BEGIN; UPDATE t SET a = 1; SELECT * FROM t ORDER BY a;'), true);
});

test('errori spiegati senza rivelare la risposta', () => {
  const [t] = parseAsciiTables(OUT);
  assert.match(compareTables({ columns: ['classe'], rows: [['maga'], ['guerriero']] }, t).reason, /colonne/);
  assert.match(compareTables({ columns: ['classe', 'somma'], rows: [] }, t).reason, /colonna 2/);
  assert.match(compareTables({ columns: ['classe', 'totale'], rows: [['maga', '500']] }, t).reason, /righe/);
  const wrong = compareTables({ columns: ['classe', 'totale'], rows: [['maga', '500'], ['guerriero', '99']] }, t);
  assert.deepEqual(wrong.diff, { row: 2, col: 2 });
  assert.deepEqual(cleanGrid({ columns: ['', ''], rows: [['', '']] }), { columns: [], rows: [] });
});
