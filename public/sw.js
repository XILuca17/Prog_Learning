// Service worker di PixelCode.
// - Ogni build ha la sua versione (?v=... nell'URL di registrazione): cache dell'app separate per build.
// - Un aggiornamento NON si attiva da solo a metà partita: la pagina mostra "Nuova versione" e il
//   giocatore sceglie quando aggiornare (messaggio SKIP_WAITING). Le cache delle build vecchie si cancellano.
// - I linguaggi (runtime WebAssembly, grandi) stanno in una cache separata che sopravvive agli aggiornamenti.
// - Le lezioni si salvano per l'uso offline (rete prima, così gli aggiornamenti arrivano).
const BUILD = new URL(self.location.href).searchParams.get('v') || 'dev';
const APP = `pixelcode-app-${BUILD}`;
const CONTENT = 'pixelcode-content';
const RUNTIMES = 'pixelcode-v1-rt'; // stesso nome della versione precedente: i linguaggi già scaricati restano
const SHELL = ['./', './index.html', './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png', './icons/apple-touch-icon.png'];

// All'installazione si salvano la pagina e i file principali che index.html richiama
// (script e stili con hash): così l'app si apre anche offline fin dalla prima visita.
async function precacheShell() {
  const c = await caches.open(APP);
  await Promise.all(SHELL.map((u) => c.add(u).catch(() => {})));
  try {
    const html = await (await fetch('./index.html', { cache: 'no-cache' })).text();
    const urls = [...html.matchAll(/(?:src|href)="(\.\/assets\/[^"]+)"/g)].map((m) => m[1]);
    // elenco generato dalla build: anche le parti caricate più tardi (livello, editor)
    try {
      urls.push(...(await (await fetch('./precache.json', { cache: 'no-cache' })).json()));
    } catch {
      /* build senza elenco */
    }
    await Promise.all([...new Set(urls)].map((u) => c.add(u).catch(() => {})));
  } catch {
    /* offline durante l'installazione: si riproverà */
  }
}

self.addEventListener('install', (e) => {
  // niente skipWaiting qui: si attiva quando la pagina della stessa versione lo chiede
  e.waitUntil(precacheShell());
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches
      .keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== APP && k !== CONTENT && k !== RUNTIMES).map((k) => caches.delete(k))))
      .then(() => self.clients.claim()),
  );
});

self.addEventListener('message', (e) => {
  if (e.data?.type === 'SKIP_WAITING') self.skipWaiting();
  if (e.data?.type === 'PRECACHE_CONTENT') e.waitUntil(precacheContent(e.data.files || []));
  if (e.data?.type === 'CACHE_ASSETS') e.waitUntil(cacheAssets(e.data.urls || []));
});

/** Salva in anticipo le lezioni, così si possono aprire anche offline. */
async function precacheContent(files) {
  const c = await caches.open(CONTENT);
  for (const f of files) {
    try {
      if (await c.match(f, { ignoreVary: true })) continue;
      const r = await fetch(f, { cache: 'no-cache' });
      if (r.ok) await c.put(f, r);
    } catch {
      return; // rete assente: si riproverà la prossima volta
    }
  }
}

/** File dell'app già scaricati prima che il service worker fosse attivo (primo avvio). */
async function cacheAssets(urls) {
  const c = await caches.open(APP);
  for (const u of urls) {
    try {
      if (!(await c.match(u, { ignoreVary: true }))) await c.add(u);
    } catch {
      /* ignora */
    }
  }
}

async function cacheFirst(cacheName, req) {
  const c = await caches.open(cacheName);
  // ignoreVary: i file con hash non cambiano mai, e alcuni server mandano "Vary: Origin"
  const hit = await c.match(req, { ignoreVary: true });
  if (hit) return hit;
  const r = await fetch(req);
  if (r.ok) c.put(req, r.clone());
  return r;
}

async function networkFirst(cacheName, req, fallbackUrl) {
  const c = await caches.open(cacheName);
  try {
    const r = await fetch(req);
    if (r.ok) c.put(req, r.clone());
    return r;
  } catch (err) {
    const hit = (await c.match(req, { ignoreVary: true })) || (await caches.match(req, { ignoreVary: true }));
    if (hit) return hit;
    if (fallbackUrl) {
      const fb = await caches.match(fallbackUrl, { ignoreVary: true });
      if (fb) return fb;
    }
    throw err;
  }
}

self.addEventListener('fetch', (e) => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== self.location.origin || url.pathname.includes('/api/')) return;
  if (url.pathname.endsWith('/version.json')) return; // sempre dalla rete: serve a scoprire le versioni nuove
  if (url.pathname.includes('/runtimes/')) return e.respondWith(cacheFirst(RUNTIMES, req));
  // file pesanti con hash (WebAssembly, compilatore TypeScript): nella cache dei linguaggi, che resta tra le versioni
  if (url.pathname.includes('/assets/') && /\.(wasm|data|zip|gz|tar|so|dat)$|typescript-/.test(url.pathname)) return e.respondWith(cacheFirst(RUNTIMES, req));
  if (url.pathname.includes('/assets/')) return e.respondWith(cacheFirst(APP, req));
  if (url.pathname.includes('/content/')) return e.respondWith(networkFirst(CONTENT, req));
  if (req.mode === 'navigate') return e.respondWith(networkFirst(APP, req, './index.html'));
  e.respondWith(networkFirst(APP, req));
});
