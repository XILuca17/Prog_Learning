// Tutorial iniziale: 4 passi brevi, saltabile, rivedibile dalle Opzioni.
import { modal } from './shell.js';
import { getSave, update } from '../game/store.js';
import { sprite } from '../art/sprites.js';

const STEPS = [
  { icon: 'globe', title: 'Benvenuto in PixelCode!', text: 'Ogni <b>mondo</b> è un linguaggio di programmazione. Scegline uno e segui il percorso: ogni livello ha una spiegazione, un esempio e un esercizio.' },
  { icon: 'play', title: 'Prova e Verifica', text: '<b>Prova</b> esegue il tuo codice: è gratis, usalo quanto vuoi. <b>Verifica</b> controlla l\'esercizio con dei test: se sbagli perdi <b>25 PV</b>. Se ti blocchi usa i <b>Suggerimenti</b>.' },
  { icon: 'sword', title: 'Boss, casse e pet', text: 'Alla fine di ogni sezione c\'è un <b>boss</b>: ogni risposta giusta con <b>Attacca</b> gli toglie PV. Se lo sconfiggi la prima volta ricevi una cassa di <b>cosmetici</b> e una di <b>pet</b>, che ti aiutano nei livelli.' },
  { icon: 'check', title: 'Progressi al sicuro', text: 'I progressi si salvano da soli su questo dispositivo, anche offline. Installa PixelCode come app (da <b>Opzioni</b>) ed esporta ogni tanto un backup.' },
];

export function showTutorial(force = false) {
  if (!force && getSave().settings.tutorialDone) return;
  let i = 0;
  const finish = () => update((s) => (s.settings.tutorialDone = true));
  const m = modal('<div class="tut"></div>', { label: 'Tutorial', onClose: finish });
  const box = m.el.querySelector('.tut');
  const render = () => {
    const st = STEPS[i];
    box.innerHTML = `${sprite(st.icon, { size: 40 })}<h2>${st.title}</h2><p>${st.text}</p>
      <p class="tut-dots" aria-label="Passo ${i + 1} di ${STEPS.length}">${STEPS.map((_, j) => (j === i ? '■' : '□')).join(' ')}</p>
      <div class="actions"><button class="btn ghost" data-skip>${i === STEPS.length - 1 ? 'Chiudi' : 'Salta'}</button>${i < STEPS.length - 1 ? '<button class="btn green" data-next>Avanti →</button>' : '<button class="btn green" data-skip>Iniziamo!</button>'}</div>`;
    box.querySelectorAll('[data-skip]').forEach((b) => (b.onclick = () => m.close()));
    box.querySelector('[data-next]')?.addEventListener('click', () => {
      i++;
      render();
    });
    box.querySelector('.btn.green')?.focus();
  };
  render();
}
