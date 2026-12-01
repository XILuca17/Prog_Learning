// Gestisce un Web Worker di esecuzione: inizializzazione, timeout, riavvio.
// Allo scadere del tempo il worker viene terminato (unico modo sicuro per fermare
// un ciclo infinito) e ricreato alla prossima esecuzione.

export class WorkerRuntime {
  constructor(createWorker, { name, initTimeoutMs = 180000, initData = {} } = {}) {
    this.initData = initData;
    this.createWorker = createWorker;
    this.name = name;
    this.initTimeoutMs = initTimeoutMs;
    this.worker = null;
    this.ready = null;
    this.seq = 0;
    this.onStatus = () => {};
  }

  assetBase() {
    return new URL(import.meta.env.BASE_URL || '/', location.href).href;
  }

  ensure() {
    if (this.ready) return this.ready;
    const w = this.createWorker();
    this.worker = w;
    this.ready = new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        this.kill();
        reject(new Error(`Il runtime ${this.name} non si è avviato in tempo.`));
      }, this.initTimeoutMs);
      const onMsg = (e) => {
        const m = e.data || {};
        if (m.type === 'status') this.onStatus(m.text, m.progress);
        else if (m.type === 'ready') {
          clearTimeout(timer);
          w.removeEventListener('message', onMsg);
          this.onStatus('', 1);
          resolve(m.info || {});
        } else if (m.type === 'init-error') {
          clearTimeout(timer);
          this.kill();
          reject(new Error(m.message || 'Errore di inizializzazione'));
        }
      };
      w.addEventListener('message', onMsg);
      w.addEventListener('error', (e) => {
        clearTimeout(timer);
        const msg = e.message || 'Errore nel worker';
        this.kill();
        reject(new Error(msg));
      });
      w.postMessage({ type: 'init', base: this.assetBase(), ...this.initData });
    });
    return this.ready;
  }

  kill() {
    if (this.worker) this.worker.terminate();
    this.worker = null;
    this.ready = null;
  }

  async exec(payload, timeoutMs = 5000) {
    await this.ensure();
    const w = this.worker;
    const id = ++this.seq;
    const t0 = performance.now();
    return new Promise((resolve) => {
      const done = () => {
        clearTimeout(timer);
        w.removeEventListener('message', onMsg);
        w.removeEventListener('error', onErr);
      };
      const timer = setTimeout(() => {
        done();
        this.kill();
        resolve({ stdout: '', stderr: '', timedOut: true, durationMs: timeoutMs });
      }, timeoutMs);
      // il worker è andato in crash (memoria esaurita, errore interno): lo ricreiamo e lo diciamo subito
      const onErr = (e) => {
        e.preventDefault?.();
        done();
        this.kill();
        resolve({ stdout: '', stderr: '', fatal: true, error: { type: 'Crash', message: 'Il programma ha fatto bloccare l\'interprete (forse troppa memoria o una ricorsione enorme). L\'ho riavviato: correggi il codice e riprova.' }, durationMs: Math.round(performance.now() - t0) });
      };
      w.addEventListener('error', onErr);
      const onMsg = (e) => {
        const m = e.data || {};
        if (m.id !== id) return;
        if (m.type === 'result') {
          done();
          // il runtime si è rotto (es. stack esaurito): lo ricreiamo alla prossima esecuzione
          if (m.result && m.result.fatal) this.kill();
          resolve({ ...m.result, durationMs: Math.round(performance.now() - t0) });
        }
      };
      w.addEventListener('message', onMsg);
      w.postMessage({ type: 'run', id, payload });
    });
  }
}
