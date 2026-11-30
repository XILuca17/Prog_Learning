// Client del runner locale (runner/server.mjs) per i linguaggi che richiedono
// un compilatore installato sul Mac. Nessuna esecuzione simulata: se il runner
// non c'è, lo diciamo chiaramente.
import { getSave } from '../game/store.js';

function base() {
  const s = getSave().settings;
  const url = (s.runnerUrl || '').trim();
  return url ? url.replace(/\/+$/, '') + '/api' : new URL('api', new URL(import.meta.env.BASE_URL || '/', location.href)).href;
}

function headers() {
  const h = { 'Content-Type': 'application/json' };
  const tok = (getSave().settings.runnerToken || '').trim();
  if (tok) h['X-PixelCode-Token'] = tok;
  return h;
}

let cache = { at: 0, value: null };

export async function localStatus(force = false) {
  if (!force && cache.value && Date.now() - cache.at < 15000) return cache.value;
  try {
    const ctl = new AbortController();
    const t = setTimeout(() => ctl.abort(), 2500);
    const r = await fetch(base() + '/health', { headers: headers(), signal: ctl.signal });
    clearTimeout(t);
    if (r.status === 401) return (cache = { at: Date.now(), value: { ok: false, reason: 'token', languages: {} } }).value;
    const j = await r.json();
    cache = { at: Date.now(), value: { ok: true, ...j } };
  } catch {
    cache = { at: Date.now(), value: { ok: false, reason: 'offline', languages: {} } };
  }
  return cache.value;
}

export async function runLocal(language, req, timeout, onStatus) {
  const st = await localStatus();
  if (!st.ok) {
    return {
      stdout: '',
      error: {
        kind: 'runner',
        message:
          st.reason === 'token'
            ? 'Il runner locale ha rifiutato il codice di abbinamento. Controllalo in Impostazioni.'
            : 'Questo linguaggio ha bisogno del runner locale sul Mac, ma non lo trovo. Avvia "npm start" sul Mac (vedi Impostazioni → Runner locale).',
      },
    };
  }
  const lang = st.languages?.[language];
  if (lang && !lang.available) {
    return {
      stdout: '',
      error: { kind: 'runner', message: `Il runner è attivo, ma sul Mac manca la toolchain per questo linguaggio. ${lang.install || ''}` },
    };
  }
  if (onStatus) onStatus('Compilo ed eseguo sul Mac (in sandbox)…');
  try {
    const r = await fetch(base() + '/run', {
      method: 'POST',
      headers: headers(),
      body: JSON.stringify({ language, code: req.code, tests: req.tests || '', mode: req.mode, stdin: req.stdin || '', timeoutMs: Math.min(timeout, 60000) }),
    });
    const j = await r.json();
    if (!r.ok) return { stdout: '', error: { kind: 'runner', message: j.error || `Errore del runner (${r.status})` } };
    return j;
  } catch (e) {
    cache.value = null;
    return { stdout: '', error: { kind: 'runner', message: `Il runner locale non risponde: ${e.message}` } };
  }
}
