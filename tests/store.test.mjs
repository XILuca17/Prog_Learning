// Test del salvataggio: corruzione, copia di riserva, spazio pieno, bozze e flush.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createStore, KEY, BACKUP_KEY, CORRUPT_PREFIX } from '../src/game/store-core.js';
import { newSave } from '../src/game/rules.js';

function fakeStorage(init = {}, { quota = Infinity } = {}) {
  const data = { ...init };
  const size = () => Object.values(data).reduce((t, v) => t + v.length, 0);
  return {
    data,
    getItem: (k) => (k in data ? data[k] : null),
    setItem(k, v) {
      const prev = data[k];
      data[k] = String(v);
      if (size() > quota) {
        if (prev === undefined) delete data[k];
        else data[k] = prev;
        const e = new Error('pieno');
        e.name = 'QuotaExceededError';
        throw e;
      }
    },
    removeItem: (k) => delete data[k],
    key: (i) => Object.keys(data)[i] ?? null,
    get length() {
      return Object.keys(data).length;
    },
  };
}

// timer finti: si eseguono a mano
function fakeTimers() {
  const q = new Map();
  let n = 0;
  return {
    setTimer: (fn) => (q.set(++n, fn), n),
    clearTimer: (id) => q.delete(id),
    runAll: () => {
      for (const [id, fn] of [...q]) {
        q.delete(id);
        fn();
      }
    },
    pending: () => q.size,
  };
}

const good = () => {
  const s = newSave(1);
  s.xp = 120;
  s.levels['python/1'] = { done: true, stars: 3 };
  return JSON.stringify(s);
};

test('salvataggio valido: si carica com\'è', () => {
  const st = createStore(fakeStorage({ [KEY]: good() }));
  assert.equal(st.loadStatus, 'ok');
  assert.equal(st.getSave().xp, 120);
});

test('salvataggio corrotto: recupero dalla copia di riserva e copia del file rotto conservata', () => {
  const storage = fakeStorage({ [KEY]: '{"xp": 12, "lev', [BACKUP_KEY]: good() });
  const st = createStore(storage, { now: () => 42 });
  assert.equal(st.loadStatus, 'recuperato');
  assert.equal(st.getSave().xp, 120);
  assert.equal(storage.data[CORRUPT_PREFIX + 42], '{"xp": 12, "lev');
});

test('salvataggio corrotto senza riserva: si riparte, ma il file rotto non si perde', () => {
  const storage = fakeStorage({ [KEY]: 'null' });
  const st = createStore(storage, { now: () => 7 });
  assert.equal(st.loadStatus, 'corrotto');
  assert.equal(st.getSave().xp, 0);
  assert.equal(storage.data[CORRUPT_PREFIX + 7], 'null');
  st.update((s) => (s.xp = 5));
  assert.equal(storage.data[CORRUPT_PREFIX + 7], 'null', 'la copia resta anche dopo il primo salvataggio');
});

test('salvataggio principale sparito: si ripristina dalla riserva', () => {
  const st = createStore(fakeStorage({ [BACKUP_KEY]: good() }));
  assert.equal(st.loadStatus, 'ripristinato');
  assert.equal(st.getSave().xp, 120);
});

test('la copia di riserva si aggiorna (subito se richiesto, altrimenti al massimo ogni minuto)', () => {
  let t = 1000000;
  const storage = fakeStorage();
  const st = createStore(storage, { now: () => t });
  st.update((s) => (s.xp = 1));
  assert.equal(JSON.parse(storage.data[BACKUP_KEY]).xp, 1);
  st.update((s) => (s.xp = 2));
  assert.equal(JSON.parse(storage.data[BACKUP_KEY]).xp, 1, 'troppo presto per una nuova copia');
  st.update((s) => (s.xp = 3), { backup: true });
  assert.equal(JSON.parse(storage.data[BACKUP_KEY]).xp, 3);
  t += 61000;
  st.update((s) => (s.xp = 4));
  assert.equal(JSON.parse(storage.data[BACKUP_KEY]).xp, 4);
});

test('bozze: niente scrittura a ogni tasto, ma flush salva tutto subito', () => {
  const storage = fakeStorage();
  const timers = fakeTimers();
  const st = createStore(storage, { setTimer: timers.setTimer, clearTimer: timers.clearTimer });
  st.setDraft('python/2', 'pri');
  st.setDraft('python/2', 'print(1)');
  assert.equal(storage.getItem(KEY), null, 'ancora nessuna scrittura');
  assert.equal(timers.pending(), 1, 'un solo salvataggio in attesa');
  timers.runAll();
  assert.equal(JSON.parse(storage.data[KEY]).drafts['python/2'], 'print(1)');
  st.setDraft('python/2', 'print(2)');
  st.flush(); // chiusura della pagina / app in background
  assert.equal(JSON.parse(storage.data[KEY]).drafts['python/2'], 'print(2)');
  assert.equal(JSON.parse(storage.data[BACKUP_KEY]).drafts['python/2'], 'print(2)');
});

test('spazio pieno: libera le bozze dei livelli completati, altrimenti avvisa', () => {
  const problems = [];
  const s = JSON.parse(good());
  s.drafts['python/1'] = 'x'.repeat(4000); // livello già completato: la bozza si può buttare
  const raw = JSON.stringify(s);
  const storage = fakeStorage({ [KEY]: raw }, { quota: raw.length + 900 });
  const st = createStore(storage, { onProblem: (k) => problems.push(k) });
  assert.equal(st.update((x) => (x.xp = 130)), true);
  assert.deepEqual(problems, ['spazio-liberato']);
  assert.equal(JSON.parse(storage.data[KEY]).xp, 130);
  assert.equal(JSON.parse(storage.data[KEY]).drafts['python/1'], undefined);
  // ora davvero pieno: nessuna bozza da buttare
  st.update((x) => (x.drafts['python/9'] = 'y'.repeat(5000)));
  assert.ok(problems.includes('spazio-pieno'));
});

test('storage che lancia sempre (navigazione privata): il gioco non si blocca', () => {
  const broken = { getItem() { throw new Error('no'); }, setItem() { throw new Error('no'); }, removeItem() { throw new Error('no'); }, key: () => null, length: 0 };
  const problems = [];
  const st = createStore(broken, { onProblem: (k) => problems.push(k) });
  assert.equal(st.loadStatus, 'nuovo');
  assert.equal(st.update((s) => (s.xp = 1)), false);
  assert.deepEqual(problems, ['scrittura']);
  assert.equal(st.getSave().xp, 1, 'si continua a giocare in memoria');
});

test('dopo il recupero il salvataggio buono viene riscritto subito', () => {
  const storage = fakeStorage({ [KEY]: 'rotto', [BACKUP_KEY]: good() });
  createStore(storage);
  assert.equal(JSON.parse(storage.data[KEY]).xp, 120);
});
