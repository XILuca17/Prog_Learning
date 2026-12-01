// Cuore del salvataggio, indipendente dal browser (si testa con uno storage finto).
//  - copia di riserva: se il salvataggio principale è corrotto si recupera dalla riserva
//  - il salvataggio illeggibile non viene mai buttato: se ne tiene una copia
//  - spazio pieno: si libera spazio (bozze vecchie, copie corrotte) e si avvisa il giocatore
//  - bozze del codice: salvate con un piccolo ritardo (niente scritture a ogni tasto) + flush in chiusura
import { migrateSave, newSave } from './rules.js';

export const KEY = 'pixelcode:save:v2';
export const BACKUP_KEY = 'pixelcode:save:v2:riserva';
export const CORRUPT_PREFIX = 'pixelcode:save:v2:corrotto:';
const OLD_KEYS = ['pixelcode:save:v1']; // versione 1: azzerata con l'aggiornamento PV/pet

function parseSave(raw) {
  const obj = JSON.parse(raw);
  if (!obj || typeof obj !== 'object' || Array.isArray(obj)) throw new Error('salvataggio non valido');
  if (typeof obj.xp !== 'number' || !obj.levels || typeof obj.levels !== 'object') throw new Error('salvataggio incompleto');
  return migrateSave(obj);
}

function isQuota(e) {
  return e && (e.name === 'QuotaExceededError' || e.name === 'NS_ERROR_DOM_QUOTA_REACHED' || e.code === 22 || e.code === 1014);
}

export function createStore(storage, { now = () => Date.now(), onProblem = () => {}, draftDelayMs = 600, backupEveryMs = 60000, setTimer = setTimeout, clearTimer = clearTimeout } = {}) {
  const listeners = new Set();
  let lastBackup = 0;
  let draftTimer = null;
  let loadStatus = 'nuovo';

  const get = (k) => {
    try {
      return storage.getItem(k);
    } catch {
      return null;
    }
  };

  function load() {
    try {
      for (const k of OLD_KEYS) storage.removeItem(k);
    } catch {
      /* storage non disponibile */
    }
    const raw = get(KEY);
    if (raw) {
      try {
        loadStatus = 'ok';
        return parseSave(raw);
      } catch {
        try {
          storage.setItem(CORRUPT_PREFIX + now(), raw); // non si butta mai nulla
        } catch {
          /* spazio pieno: pazienza, almeno proviamo la riserva */
        }
      }
    }
    const backup = get(BACKUP_KEY);
    if (backup) {
      try {
        const s = parseSave(backup);
        loadStatus = raw ? 'recuperato' : 'ripristinato';
        return s;
      } catch {
        /* anche la riserva è illeggibile */
      }
    }
    loadStatus = raw ? 'corrotto' : 'nuovo';
    return newSave(now());
  }

  let save = load();

  /** Libera spazio: bozze di livelli già completati e copie corrotte vecchie. */
  function freeSpace() {
    let freed = false;
    for (const k of Object.keys(save.drafts || {})) {
      if (save.levels[k]?.done) {
        delete save.drafts[k];
        freed = true;
      }
    }
    try {
      for (let i = storage.length - 1; i >= 0; i--) {
        const k = storage.key(i);
        if (k && k.startsWith(CORRUPT_PREFIX)) {
          storage.removeItem(k);
          freed = true;
        }
      }
    } catch {
      /* ignora */
    }
    return freed;
  }

  function write({ backup = false } = {}) {
    const data = JSON.stringify(save);
    const attempt = () => {
      storage.setItem(KEY, data);
      if (backup || now() - lastBackup >= backupEveryMs) {
        storage.setItem(BACKUP_KEY, data);
        lastBackup = now();
      }
    };
    try {
      attempt();
      return true;
    } catch (e) {
      if (isQuota(e) && freeSpace()) {
        try {
          storage.setItem(KEY, JSON.stringify(save));
          onProblem('spazio-liberato');
          return true;
        } catch {
          /* ancora pieno */
        }
      }
      onProblem(isQuota(e) ? 'spazio-pieno' : 'scrittura');
      return false;
    }
  }

  function notify() {
    for (const fn of listeners) fn(save);
  }

  // dopo un recupero si riscrive subito il salvataggio buono (al posto di quello rotto o mancante)
  if (loadStatus === 'recuperato' || loadStatus === 'ripristinato' || loadStatus === 'corrotto') write();

  const api = {
    get loadStatus() {
      return loadStatus;
    },
    getSave: () => save,
    /** Salva subito (e avvisa chi ascolta). backup: true forza anche la copia di riserva. */
    commit(opts) {
      if (draftTimer) {
        clearTimer(draftTimer);
        draftTimer = null;
      }
      const ok = write(opts);
      notify();
      return ok;
    },
    update(fn, opts) {
      fn(save);
      return api.commit(opts);
    },
    /** Bozza del codice: in memoria subito, su disco dopo un attimo di pausa. */
    setDraft(key, value) {
      save.drafts[key] = value;
      if (draftTimer) clearTimer(draftTimer);
      draftTimer = setTimer(() => {
        draftTimer = null;
        write();
      }, draftDelayMs);
    },
    /** Scrive subito tutto ciò che è in sospeso (chiusura della pagina, app in background). */
    flush() {
      if (draftTimer) {
        clearTimer(draftTimer);
        draftTimer = null;
      }
      return write({ backup: true });
    },
    replace(next) {
      save = next;
      return api.commit({ backup: true });
    },
    subscribe(fn) {
      listeners.add(fn);
      return () => listeners.delete(fn);
    },
  };
  return api;
}
