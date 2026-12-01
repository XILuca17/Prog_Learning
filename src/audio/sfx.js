// Effetti sonori e musichetta 8 bit generati al volo con WebAudio (nessun file audio).
import { getSave } from '../game/store.js';

let ctx = null;
let master = null;
let musicTimer = null;

function ac() {
  if (!ctx) {
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return null;
    ctx = new AC();
    master = ctx.createGain();
    master.gain.value = 0.18;
    master.connect(ctx.destination);
  }
  if (ctx.state === 'suspended') ctx.resume();
  // volume scelto nelle Opzioni (0–1): 0.6 corrisponde al livello originale
  master.gain.value = 0.3 * Math.max(0, Math.min(1, getSave().settings.volume ?? 0.6));
  return ctx;
}

function tone(freq, start, dur, { type = 'square', vol = 1, slide = 0 } = {}) {
  const c = ac();
  if (!c) return;
  const o = c.createOscillator();
  const g = c.createGain();
  o.type = type;
  const t = c.currentTime + start;
  o.frequency.setValueAtTime(freq, t);
  if (slide) o.frequency.linearRampToValueAtTime(freq + slide, t + dur);
  g.gain.setValueAtTime(0.0001, t);
  g.gain.exponentialRampToValueAtTime(vol, t + 0.01);
  g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  o.connect(g).connect(master);
  o.start(t);
  o.stop(t + dur + 0.02);
}

const N = (n) => 440 * Math.pow(2, (n - 69) / 12);

const SOUNDS = {
  click: () => tone(N(84), 0, 0.04, { vol: 0.4 }),
  coin: () => {
    tone(N(83), 0, 0.07);
    tone(N(88), 0.07, 0.18);
  },
  success: () => [72, 76, 79, 84].forEach((n, i) => tone(N(n), i * 0.08, 0.12)),
  fail: () => {
    tone(N(60), 0, 0.15, { slide: -40 });
    tone(N(55), 0.15, 0.25, { slide: -60 });
  },
  hurt: () => tone(N(50), 0, 0.25, { type: 'sawtooth', slide: -80, vol: 0.6 }),
  levelup: () => [67, 71, 74, 79, 83, 86].forEach((n, i) => tone(N(n), i * 0.07, 0.14, { type: i % 2 ? 'square' : 'triangle' })),
  boss: () => [48, 47, 46, 45].forEach((n, i) => tone(N(n), i * 0.18, 0.2, { type: 'sawtooth', vol: 0.5 })),
  hint: () => {
    tone(N(79), 0, 0.06, { type: 'triangle' });
    tone(N(86), 0.06, 0.12, { type: 'triangle' });
  },
  badge: () => [76, 79, 83, 88, 91].forEach((n, i) => tone(N(n), i * 0.06, 0.18, { type: 'triangle' })),
  run: () => tone(N(72), 0, 0.05, { type: 'triangle', vol: 0.5 }),
};

export function sfx(name) {
  if (!getSave().settings.sound) return;
  try {
    SOUNDS[name]?.();
  } catch {
    /* audio non disponibile */
  }
}

// Musichetta originale in loop (melodia + basso), molto leggera.
const MELODY = [72, 0, 76, 79, 77, 0, 74, 0, 72, 74, 76, 0, 71, 0, 67, 0, 69, 0, 72, 76, 74, 0, 71, 0, 72, 0, 0, 0, 67, 69, 71, 0];
const BASS = [48, 48, 55, 55, 53, 53, 50, 50];

export function setMusic(on) {
  clearInterval(musicTimer);
  musicTimer = null;
  if (!on) return;
  const c = ac();
  if (!c) return;
  let step = 0;
  const beat = 0.16;
  musicTimer = setInterval(() => {
    if (!getSave().settings.music || document.hidden) return;
    const n = MELODY[step % MELODY.length];
    if (n) tone(N(n), 0, beat * 0.9, { type: 'square', vol: 0.18 });
    if (step % 4 === 0) tone(N(BASS[(step / 4) % BASS.length]), 0, beat * 3.6, { type: 'triangle', vol: 0.35 });
    step++;
  }, beat * 1000);
}
