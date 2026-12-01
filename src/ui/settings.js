// Impostazioni: suoni, animazioni, salvataggi, runner locale, uso offline.
import { getSave, update, exportSave, importSaveFile, resetSave } from '../game/store.js';
import { RUNTIMES, warmUp } from '../runtimes/registry.js';
import { localStatus } from '../runtimes/local.js';
import { loadWorlds } from '../engine/content.js';
import { setMusic, sfx } from '../audio/sfx.js';
import { esc } from './markdown.js';
import { confirmBox, toast } from './shell.js';
import { isPhone, device } from './device.js';

export async function renderSettings(main) {
  const s = getSave().settings;
  const worlds = await loadWorlds();
  main.innerHTML = `<h1>Impostazioni</h1>
  <div class="panel settings">
    <h2 style="margin-top:0">Gioco</h2>
    <div class="row"><div><b>Effetti sonori</b><br><span class="muted">Suoni 8 bit per azioni, vittorie ed errori.</span></div><input type="checkbox" class="switch" data-set="sound" ${s.sound ? 'checked' : ''} aria-label="Effetti sonori"></div>
    <div class="row"><div><b>Volume</b><br><span class="muted">Per effetti e musica.</span></div><input type="range" min="0" max="1" step="0.1" value="${s.volume ?? 0.6}" data-volume aria-label="Volume" class="range"></div>
    <div class="row"><div><b>Musica</b><br><span class="muted">Una melodia chiptune originale in sottofondo.</span></div><input type="checkbox" class="switch" data-set="music" ${s.music ? 'checked' : ''} aria-label="Musica"></div>
    <div class="row only-browser"><div><b>Installa come app</b><br><span class="muted">Schermo intero, funziona offline e i progressi non vengono cancellati dal browser.</span></div><a class="btn small green" href="#/installa">Come si fa</a></div>
    <div class="row"><div><b>Animazioni</b><br><span class="muted">Coriandoli, rimbalzi e scosse.</span></div><input type="checkbox" class="switch" data-set="animations" ${s.animations ? 'checked' : ''} aria-label="Animazioni"></div>
    <div class="row"><div><b>Dimensione del testo</b><br><span class="muted">Ingrandisce lezioni, pulsanti e menu.</span></div><div class="choices">${[[1, 'Normale'], [1.15, 'Grande'], [1.3, 'Molto grande']].map(([v, n]) => `<button type="button" data-ui="${v}" aria-pressed="${(s.uiScale || 1) === v}">${n}</button>`).join('')}</div></div>
    <div class="row"><div><b>Tutorial</b><br><span class="muted">I comandi principali in 4 passi.</span></div><button class="btn small" data-tutorial>Rivedi il tutorial</button></div>
    <div class="row"><div><b>Dimensione del codice</b><br><span class="muted">Dispositivo riconosciuto: ${device.type === 'phone' ? 'telefono 📱' : device.type === 'tablet' ? 'tablet' : 'computer 💻'}</span></div><div class="choices">${(device.touch ? [16, 18, 20] : [13, 15, 17, 19]).map((n) => `<button type="button" data-font="${n}" aria-pressed="${s.fontSize === n}">${n}px</button>`).join('')}</div></div>
  </div>
  <div class="panel settings" style="margin-top:18px">
    <h2 style="margin-top:0">Salvataggi</h2>
    <p class="muted">I progressi restano solo su questo dispositivo. Esportali per farne una copia o spostarli sul telefono.</p>
    <div class="toolbar">
      <button class="btn" data-export>Esporta progressi</button>
      <label class="btn ghost" tabindex="0">Importa progressi<input type="file" accept="application/json,.json" data-import hidden></label>
      <button class="btn red small" data-reset>Azzera tutto</button>
    </div>
  </div>
  <div class="panel settings" style="margin-top:18px">
    <h2 style="margin-top:0">Runner locale (Java, C#, Kotlin, Swift, Rust, Bash)</h2>
    <p>Questi linguaggi usano i compilatori installati sul Mac, eseguiti in una <b>sandbox</b> senza rete e senza accesso ai tuoi file. Avvia sul Mac <code>npm start</code>.</p>
    <p class="muted">Dal telefono: avvia sul Mac <code>npm run start:lan</code>, apri dal telefono l'indirizzo che compare e inserisci qui il codice di abbinamento. Se apri l'app direttamente da quell'indirizzo, lascia vuoto il campo "Indirizzo".</p>
    <div class="row"><div><b>Indirizzo del runner</b><br><span class="muted">Vuoto = stesso indirizzo dell'app.</span></div><input type="url" data-runner-url placeholder="http://192.168.1.20:5178" value="${esc(s.runnerUrl)}"></div>
    <div class="row"><div><b>Codice di abbinamento</b><br><span class="muted">Serve solo in modalità rete (telefono).</span></div><input type="password" aria-label="Codice di abbinamento del runner" data-runner-token value="${esc(s.runnerToken)}" autocomplete="off"></div>
    <div class="toolbar"><button class="btn small blue" data-runner-check>Controlla</button><span class="runner-state muted"></span></div>
    <div class="table-wrap" style="margin-top:12px"><table class="feas"><thead><tr><th>Mondo</th><th>Esecuzione</th><th>Offline</th><th>Telefono</th><th>Stato</th></tr></thead><tbody>
      ${worlds
        .map((w) => {
          const rt = RUNTIMES[w.runtime];
          const phone = rt.where === 'local' ? '🔶 tramite Mac' : rt.phone === 'heavy' ? '⚠️ pesante' : '✅';
          return `<tr data-w="${w.runtime}"><td>${esc(w.name)}</td><td>${esc(rt.label)}</td><td>${rt.where === 'local' ? '✅ (Mac)' : '✅'}</td><td>${phone}</td><td class="st">${rt.where === 'local' ? '…' : `<button class="btn small ghost" data-dl="${w.runtime}">Scarica${rt.size && rt.size !== '—' ? ` (${rt.size})` : ''}</button>`}</td></tr>`;
        })
        .join('')}
    </tbody></table></div>
    <p class="muted">"Scarica" prepara il linguaggio e lo salva per l'uso offline. Nessun codice viene mai inviato a servizi esterni.</p>
  </div>`;

  main.querySelectorAll('[data-set]').forEach((el) =>
    el.addEventListener('change', () => {
      update((st) => (st.settings[el.dataset.set] = el.checked));
      if (el.dataset.set === 'music') setMusic(el.checked);
      sfx('click');
    }),
  );
  main.querySelector('[data-volume]').addEventListener('change', (e) => {
    update((st) => (st.settings.volume = Number(e.target.value)));
    sfx('coin');
  });
  main.querySelectorAll('[data-ui]').forEach((b) =>
    b.addEventListener('click', () => {
      update((st) => (st.settings.uiScale = Number(b.dataset.ui)));
      renderSettings(main);
    }),
  );
  main.querySelector('[data-tutorial]').addEventListener('click', () => import('./tutorial.js').then((m) => m.showTutorial(true)));
  main.querySelectorAll('[data-font]').forEach((b) =>
    b.addEventListener('click', () => {
      update((st) => (st.settings.fontSize = Number(b.dataset.font)));
      renderSettings(main);
    }),
  );
  main.querySelector('[data-export]').onclick = () => exportSave();
  main.querySelector('[data-import]').onchange = async (e) => {
    const f = e.target.files[0];
    if (!f) return;
    if (!(await confirmBox('Importare questo salvataggio? Sostituirà i progressi attuali.', { ok: 'Importa' }))) return;
    const r = await importSaveFile(f);
    toast(r.ok ? 'Progressi importati!' : esc(r.reason), { icon: r.ok ? 'check' : 'skull' });
    if (r.ok) renderSettings(main);
  };
  main.querySelector('[data-reset]').onclick = async () => {
    if (!(await confirmBox('Vuoi davvero cancellare TUTTI i progressi? Non si può annullare (a meno che tu non abbia esportato una copia).', { ok: 'Cancella tutto' }))) return;
    resetSave();
    toast('Progressi azzerati.', { icon: 'skull' });
    renderSettings(main);
  };
  const urlIn = main.querySelector('[data-runner-url]');
  const tokIn = main.querySelector('[data-runner-token]');
  urlIn.onchange = () => update((st) => (st.settings.runnerUrl = urlIn.value.trim()));
  tokIn.onchange = () => update((st) => (st.settings.runnerToken = tokIn.value.trim()));
  const check = async () => {
    const out = main.querySelector('.runner-state');
    out.textContent = 'controllo…';
    const st = await localStatus(true);
    if (!st.ok) out.textContent = st.reason === 'token' ? '✘ codice di abbinamento errato' : '✘ runner non raggiungibile';
    else out.textContent = `✔ runner attivo (sandbox: ${st.sandbox || '?'})`;
    main.querySelectorAll('tr[data-w]').forEach((tr) => {
      const id = tr.dataset.w;
      if (RUNTIMES[id].where !== 'local') return;
      const l = st.languages?.[id];
      tr.querySelector('.st').innerHTML = !st.ok ? '—' : l?.available ? `✔ ${esc(l.version || '')}` : `✘ ${esc(l?.install || 'non disponibile')}`;
    });
  };
  main.querySelector('[data-runner-check]').onclick = check;
  check();
  main.querySelectorAll('[data-dl]').forEach((b) =>
    b.addEventListener('click', async () => {
      const id = b.dataset.dl;
      b.disabled = true;
      try {
        await warmUp(id, (t, p) => (b.textContent = p && p < 1 ? `${Math.round(p * 100)}%` : t || '…'));
        b.textContent = '✔ pronto';
      } catch (e) {
        b.textContent = '✘ errore';
        toast(esc(e.message), { icon: 'skull' });
      }
    }),
  );
}
