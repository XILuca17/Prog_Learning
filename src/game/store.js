// Salvataggio locale (localStorage) con copia di riserva, esportazione e importazione.
// La logica è in store-core.js (testata); qui la colleghiamo al browser.
import { migrateSave, newSave, validateImport } from './rules.js';
import { createStore } from './store-core.js';

const MESSAGES = {
  'spazio-pieno': 'Lo spazio del browser è pieno: i progressi più recenti potrebbero non essere salvati. Esporta un backup dalle Opzioni.',
  'spazio-liberato': 'Spazio quasi pieno: ho cancellato le bozze dei livelli già completati per salvare i progressi.',
  scrittura: 'Non riesco a salvare i progressi (forse sei in navigazione privata). Esporta un backup dalle Opzioni.',
};

let memory = {};
const storage = (() => {
  try {
    const k = '__pixelcode_test__';
    localStorage.setItem(k, '1');
    localStorage.removeItem(k);
    return localStorage;
  } catch {
    // localStorage bloccato: si gioca lo stesso, ma senza salvataggi permanenti
    return {
      getItem: (k) => (k in memory ? memory[k] : null),
      setItem: (k, v) => (memory[k] = String(v)),
      removeItem: (k) => delete memory[k],
      key: (i) => Object.keys(memory)[i] ?? null,
      get length() {
        return Object.keys(memory).length;
      },
    };
  }
})();

let lastProblem = 0;
const store = createStore(storage, {
  onProblem(kind) {
    // al massimo un avviso ogni 30 secondi
    if (Date.now() - lastProblem < 30000) return;
    lastProblem = Date.now();
    window.dispatchEvent(new CustomEvent('pixelcode:salvataggio', { detail: { kind, message: MESSAGES[kind] || MESSAGES.scrittura } }));
  },
});

/** Com'è andato il caricamento: 'ok', 'nuovo', 'recuperato' (dalla riserva), 'ripristinato', 'corrotto'. */
export const loadStatus = store.loadStatus;
export const getSave = store.getSave;
export const commit = store.commit;
export const update = store.update;
export const subscribe = store.subscribe;
export const setDraft = store.setDraft;
export const flushSave = store.flush;

// Nulla si perde chiudendo la pagina o mandando l'app in background (su iOS spesso non arriva "beforeunload").
if (typeof window !== 'undefined') {
  window.addEventListener('pagehide', () => store.flush());
  window.addEventListener('beforeunload', () => store.flush());
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') store.flush();
  });
}

/** Chiede al browser di non cancellare i dati del sito (importante su iOS/Safari). */
export async function requestPersistentStorage() {
  try {
    if (navigator.storage?.persist && !(await navigator.storage.persisted())) return await navigator.storage.persist();
    return true;
  } catch {
    return false;
  }
}

export function exportSave() {
  const payload = { app: 'pixelcode', exportedAt: new Date().toISOString(), save: getSave() };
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
  store.replace(migrateSave(obj.save));
  return { ok: true };
}

export function resetSave() {
  store.replace(newSave());
}
