// Installazione come app: rilevamento della modalità app, pulsante "Installa" (Chrome/Android/desktop),
// guida passo passo per iPhone/iPad (Safari non ha un pulsante di installazione automatico).
import { esc } from './markdown.js';
import { sprite } from '../art/sprites.js';
import { toast } from './shell.js';

let deferredPrompt = null;

export const isStandalone = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
const ua = () => navigator.userAgent || '';
export const isIOS = () => /iPad|iPhone|iPod/.test(ua()) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
const isAndroid = () => /Android/i.test(ua());

export function setupInstall() {
  document.documentElement.classList.toggle('standalone', isStandalone());
  window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    deferredPrompt = e;
    document.documentElement.classList.add('can-install');
  });
  window.addEventListener('appinstalled', () => {
    deferredPrompt = null;
    document.documentElement.classList.remove('can-install');
    toast('PixelCode è installata! Ora la trovi tra le tue app.', { icon: 'check' });
  });
  // iOS Safari: blocca il pinch-zoom sull'interfaccia di gioco (non sul testo delle lezioni)
  document.addEventListener('gesturestart', (e) => {
    if (!e.target.closest?.('.lesson, pre, .cm-content')) e.preventDefault();
  });
}

export async function promptInstall() {
  if (!deferredPrompt) return false;
  deferredPrompt.prompt();
  const choice = await deferredPrompt.userChoice.catch(() => null);
  deferredPrompt = null;
  document.documentElement.classList.remove('can-install');
  return choice?.outcome === 'accepted';
}

export function renderInstall(main) {
  const already = isStandalone();
  const steps = (list) => `<ol class="install-steps">${list.map((x) => `<li>${x}</li>`).join('')}</ol>`;
  main.innerHTML = `<h1>${sprite('play', { size: 20 })} Installa PixelCode</h1>
    ${already ? '<aside class="tip">Stai già usando PixelCode come app. 🎉</aside>' : ''}
    <p>Installata, PixelCode si apre a schermo intero come un'app, funziona anche <b>offline</b> e il browser non cancella i tuoi progressi. È gratis e non serve nessuno store.</p>
    <div class="install-now" ${deferredPrompt ? '' : 'hidden'}><button class="btn green" data-install>${sprite('check', { size: 14 })} Installa adesso</button></div>
    <div class="install-grid">
      <section class="panel ${isIOS() ? 'mine' : ''}"><h2>iPhone e iPad</h2>
        ${steps([
          'Apri questa pagina con <b>Safari</b> (con altri browser su iPhone l\'opzione può mancare).',
          'Tocca il pulsante <b>Condividi</b> (il quadrato con la freccia verso l\'alto, in basso o in alto a destra).',
          'Scorri e tocca <b>Aggiungi alla schermata Home</b>.',
          'Lascia attivo <b>Apri come app web</b> (se compare) e tocca <b>Aggiungi</b>.',
          'Apri PixelCode dall\'icona sulla Home.',
        ])}</section>
      <section class="panel ${isAndroid() ? 'mine' : ''}"><h2>Android</h2>
        ${steps([
          'Apri questa pagina con <b>Chrome</b>.',
          'Tocca <b>Installa adesso</b> qui sopra, se compare. Altrimenti tocca il menu <b>⋮</b> in alto a destra.',
          'Scegli <b>Installa app</b> (o <b>Aggiungi a schermata Home</b>) e conferma.',
          'Apri PixelCode dall\'icona tra le app.',
        ])}</section>
      <section class="panel ${!isIOS() && !isAndroid() ? 'mine' : ''}"><h2>Computer</h2>
        ${steps([
          'Con <b>Chrome</b> o <b>Edge</b>: clicca l\'icona di installazione nella barra degli indirizzi (uno schermo con la freccia), oppure il menu → <b>Installa PixelCode</b>.',
          'Con <b>Safari su Mac</b> (macOS 14+): menu <b>File → Aggiungi al Dock</b>.',
        ])}</section>
    </div>
    <p class="muted">Per disinstallare: tieni premuta l'icona e scegli Rimuovi/Disinstalla. I progressi restano sul dispositivo finché non cancelli i dati del sito: esportali da <a href="#/impostazioni">Opzioni</a> per sicurezza.</p>`;
  main.querySelector('[data-install]')?.addEventListener('click', async () => {
    if (await promptInstall()) toast('Installazione avviata!', { icon: 'check' });
  });
  void esc;
}
