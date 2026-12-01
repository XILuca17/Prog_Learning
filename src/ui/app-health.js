// Salute dell'app: aggiornamenti sicuri del service worker, stato offline, errori imprevisti,
// problemi di salvataggio e richiesta di spazio persistente.
import { toast } from './shell.js';
import { loadStatus, requestPersistentStorage, flushSave } from '../game/store.js';
import { contentFileUrls } from '../engine/content.js';

/* global __BUILD_ID__ */
const BUILD_ID = typeof __BUILD_ID__ !== 'undefined' ? __BUILD_ID__ : 'dev';

function banner(id, html, actions = []) {
  let el = document.getElementById(id);
  if (!el) {
    el = document.createElement('div');
    el.id = id;
    el.className = 'app-banner';
    el.setAttribute('role', 'status');
    document.body.appendChild(el);
  }
  el.innerHTML = `<span>${html}</span>${actions.map((a, i) => `<button type="button" class="btn small ${a.cls || ''}" data-i="${i}">${a.label}</button>`).join('')}`;
  el.querySelectorAll('button').forEach((b) => (b.onclick = () => actions[Number(b.dataset.i)].run()));
  return el;
}
const removeBanner = (id) => document.getElementById(id)?.remove();

let userWantsUpdate = false;

function showUpdate() {
  banner('update-banner', '✨ È pronta una nuova versione di PixelCode.', [
    {
      label: 'Aggiorna',
      cls: 'green',
      run: () => {
        userWantsUpdate = true;
        flushSave();
        location.reload(); // la pagina nuova attiverà il suo service worker
      },
    },
    { label: 'Dopo', cls: 'ghost', run: () => removeBanner('update-banner') },
  ]);
}

/** C'è una build più nuova sul server? (version.json non passa mai dalla cache) */
async function checkVersion() {
  try {
    const r = await fetch(`./version.json?t=${Date.now()}`, { cache: 'no-store' });
    if (!r.ok) return;
    const { build } = await r.json();
    if (build && build !== BUILD_ID) showUpdate();
  } catch {
    /* offline: riproveremo */
  }
}

export function setupServiceWorker() {
  if (!('serviceWorker' in navigator) || !import.meta.env.PROD) return;
  // Se un'altra scheda attiva una versione nuova, questa NON si ricarica da sola a metà partita:
  // mostra l'avviso e lascia scegliere.
  navigator.serviceWorker.addEventListener('controllerchange', () => {
    const url = navigator.serviceWorker.controller?.scriptURL || '';
    if (url.includes(`v=${encodeURIComponent(BUILD_ID)}`)) return; // è la versione di questa pagina: tutto a posto
    if (userWantsUpdate) location.reload();
    else showUpdate();
  });
  // il controllo delle versioni funziona anche se la registrazione fallisce (app aperta offline)
  document.addEventListener('visibilitychange', () => document.visibilityState === 'visible' && checkVersion());
  window.addEventListener('online', checkVersion);
  setInterval(checkVersion, 60 * 60 * 1000);
  checkVersion();
  navigator.serviceWorker
    .register(`./sw.js?v=${encodeURIComponent(BUILD_ID)}`)
    .then((reg) => {
      // Il service worker in attesa appartiene a QUESTA versione della pagina: attivarlo è sicuro.
      const activateIfMine = (w) => {
        if (w && w.scriptURL.includes(`v=${encodeURIComponent(BUILD_ID)}`)) w.postMessage({ type: 'SKIP_WAITING' });
      };
      activateIfMine(reg.waiting);
      reg.addEventListener('updatefound', () => {
        const nw = reg.installing;
        nw?.addEventListener('statechange', () => nw.state === 'installed' && activateIfMine(nw));
      });
      // salva le lezioni per l'uso offline (in sottofondo, solo se online)
      navigator.serviceWorker.ready.then(async (r) => {
        if (!navigator.onLine) return;
        try {
          // i file dell'app scaricati prima che il service worker fosse attivo (primo avvio)
          const assets = performance
            .getEntriesByType('resource')
            .map((e) => e.name)
            .filter((u) => u.startsWith(location.origin) && u.includes('/assets/'));
          r.active?.postMessage({ type: 'CACHE_ASSETS', urls: assets });
          r.active?.postMessage({ type: 'PRECACHE_CONTENT', files: await contentFileUrls() });
        } catch {
          /* riproveremo al prossimo avvio */
        }
      });
    })
    .catch(() => {});
}

export function setupHealth() {
  // Offline / online
  const net = () => {
    if (navigator.onLine) removeBanner('offline-banner');
    else banner('offline-banner', '📡 Sei offline: puoi giocare le lezioni e i linguaggi già scaricati. I progressi restano salvati sul dispositivo.');
  };
  window.addEventListener('online', () => {
    net();
    toast('Di nuovo online!', { icon: 'check' });
  });
  window.addEventListener('offline', net);
  net();

  // Problemi di salvataggio (spazio pieno, navigazione privata…)
  window.addEventListener('pixelcode:salvataggio', (e) => toast(e.detail.message, { icon: 'skull', ms: 7000 }));
  if (loadStatus === 'recuperato') toast('Il salvataggio era danneggiato: ho recuperato i progressi dalla copia di riserva.', { icon: 'check', ms: 7000 });
  if (loadStatus === 'corrotto') toast('Il salvataggio era illeggibile e non c\'era una copia di riserva: si riparte da zero. Ne ho conservato una copia per sicurezza.', { icon: 'skull', ms: 9000 });

  // Un file dell'app non si carica più (di solito: è uscita una versione nuova) → proponi di aggiornare
  window.addEventListener('vite:preloadError', (e) => {
    e.preventDefault();
    banner('update-banner', 'Una parte dell\'app non si è caricata (forse è uscita una nuova versione).', [{ label: 'Ricarica', cls: 'green', run: () => (flushSave(), location.reload()) }]);
  });

  // Errori imprevisti: mai una schermata bloccata, al massimo un avviso
  let last = 0;
  const report = (err) => {
    console.error(err);
    if (Date.now() - last < 10000) return;
    last = Date.now();
    toast('Ops, qualcosa è andato storto. I tuoi progressi sono salvati: se qualcosa non risponde, torna alla mappa.', { icon: 'bug', ms: 6000 });
  };
  window.addEventListener('error', (e) => {
    if (e.target && e.target !== window) return; // immagini/script mancanti: gestiti altrove
    report(e.error || e.message);
  });
  window.addEventListener('unhandledrejection', (e) => report(e.reason));

  // Chiedi di non cancellare i dati (Safari li cancella dopo 7 giorni senza uso se l'app non è installata)
  window.addEventListener('pointerdown', () => requestPersistentStorage(), { once: true });
}
