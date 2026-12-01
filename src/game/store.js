// Salvataggio locale (localStorage) con esportazione/importazione.
import { migrateSave, newSave, validateImport } from './rules.js';

const KEY = 'pixelcode:save:v2';
// Con la versione 2 tutti i profili ripartono da zero: il vecchio salvataggio viene cancellato.
const OLD_KEYS = ['pixelcode:save:v1'];
const listeners = new Set();
let save = load();

function load() {
  try {
    for (const k of OLD_KEYS) localStorage.removeItem(k);
    const raw = localStorage.getItem(KEY);
    return raw ? migrateSave(JSON.parse(raw)) : newSave();
  } catch {
    return newSave();
  }
}

export function getSave() {
  return save;
}

export function commit() {
  try {
    localStorage.setItem(KEY, JSON.stringify(save));
  } catch (e) {
    console.warn('Salvataggio non riuscito', e);
  }
  for (const fn of listeners) fn(save);
}

export function update(fn) {
  fn(getSave());
  commit();
}

export function subscribe(fn) {
  listeners.add(fn);
  return () => listeners.delete(fn);
}

export function exportSave() {
  const payload = { app: 'pixelcode', exportedAt: new Date().toISOString(), save };
  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  const d = new Date();
  a.download = `pixelcode-salvataggio-${d.toISOString().slice(0, 10)}.json`;
  a.href = URL.createObjectURL(blob);
  document.body.appendChild(a);
  a.click();
  setTimeout(() => {
    URL.revokeObjectURL(a.href);
    a.remove();
  }, 1000);
}

export async function importSaveFile(file) {
  let obj;
  try {
    obj = JSON.parse(await file.text());
  } catch {
    return { ok: false, reason: 'Il file non è un JSON valido.' };
  }
  const err = validateImport(obj);
  if (err) return { ok: false, reason: err };
  save = migrateSave(obj.save);
  commit();
  return { ok: true };
}

export function resetSave() {
  save = newSave();
  commit();
}
