// Boss in pixel art originale (20x18). Ogni sezione di un mondo ha un boss più ostile del
// precedente, colorato come le rarità: verde, blu, viola, rosso, giallo, bianco.
// I disegni sono simmetrici: si scrive la metà sinistra (10 colonne) e viene specchiata.
// c/C = colore del boss (chiaro/scuro), k = contorno, le altre lettere sono la palette PAL.
import { PAL } from './sprites.js';

const half = (rows) => rows.map((r) => r + [...r].reverse().join(''));

export const BOSS_TIERS = ['#4cc94c', '#3b8bff', '#a45dff', '#e8455a', '#ffd35c', '#f4f1e8'];

export const BOSS_DESIGNS = [
  {
    id: 'rana',
    name: 'Rana Gracidante',
    taunt: 'Cra cra! Non passerai il mio stagno!',
    rows: half([
      '..........',
      '..........',
      '..........',
      '...kkkk...',
      '..kwwwwk..',
      '..kwwkkk..',
      '..kwwkkkkk',
      '..kkwwwccc',
      '.kcckkkccc',
      'kccccccccc',
      'kcckcccccc',
      'kcccrkkkkk',
      'kccccrrrrr',
      'kCcccccyyy',
      '.kCccyyyyy',
      'kcCCcCyyyy',
      'kccCkkkkkk',
      'kkkkk.....',
    ]),
  },
  {
    id: 'scorpione',
    name: 'Scorpione d\'Acciaio',
    taunt: 'Il mio pungiglione trova ogni bug... anche il tuo!',
    rows: [
      '.kk........kk...kk..',
      'kcck......kcck.kyyk.',
      'kc.ck....kc.ck.kyk..',
      'kcCck....kcCck..kck.',
      '.kcck....kcck...kcck',
      '..kcck..kcck.....kck',
      '...kcckkcck......kck',
      '...kcrccrck.....kcck',
      '..kccccccccck..kcck.',
      'k.kcCccccCcck.kcck..',
      '.kkccccccccck.kck...',
      'k.kcCccccCcck.kck...',
      '.kkccccccccck.kck...',
      'k.kkcCccCcckkkcck...',
      '....kcccccccccck....',
      '.....kkkkkkkkkk.....',
      '....................',
      '....................',
    ],
  },
  {
    id: 'ragno',
    name: 'Ragno dell\'Ombra',
    taunt: 'Sei finito nella mia ragnatela di puntatori!',
    rows: half([
      '..........',
      'k.........',
      '.k...kkkkk',
      '..k.kccccc',
      'k..kcccrcr',
      '.k.kccrcrc',
      '..kkcccccc',
      'kk.kcccckw',
      '..k.kkkkkw',
      '.k.kcCcccc',
      'k.kcCcCccc',
      '.kkcCccCcc',
      'k.kcCcCccc',
      '.k.kcCcccc',
      'k...kcCCcc',
      '.....kkkkk',
      '..........',
      '..........',
    ]),
  },
  {
    id: 'demone',
    name: 'Demone Cremisi',
    taunt: 'Brucerò il tuo codice riga per riga!',
    rows: half([
      '......k...',
      'k.....kwk.',
      'kk.....kwk',
      'kck....kkk',
      'kcck..kccc',
      'kccck.kccc',
      'kcccckcyyk',
      'kcCcckcyky',
      'kcCCckcccc',
      '.kCCkkckkk',
      '..kk.kckww',
      '.....kcckw',
      '....kcCccc',
      '...kcCCccc',
      '...kcCkccc',
      '....kck.kc',
      '...kkk..kk',
      '..........',
    ]),
  },
  {
    id: 'drago-oro',
    name: 'Drago Dorato',
    taunt: 'Il mio tesoro non lo avrai mai, piccolo programmatore!',
    rows: half([
      '..........',
      '.......k.k',
      'k.....kckc',
      'kk....kccc',
      'kck..kcccc',
      'kcck.kcwkc',
      'kccckkcwwc',
      'kcCcckcccc',
      'kcCCckcckk',
      'kcCCCkckor',
      '.kCCCkckry',
      '..kCkkcckk',
      '...k.kcCcc',
      '....kcCCyy',
      '...kccCyyy',
      '...kcCkccc',
      '..kkck.kcc',
      '..kkkk.kkk',
    ]),
  },
  {
    id: 'spettro',
    name: 'Re Spettro Bianco',
    taunt: 'Nessun eroe è mai uscito vivo dal mio regno.',
    rows: half([
      '....y.y.y.',
      '....yyyyyy',
      '....yryyby',
      '...kkkkkkk',
      '...kwwwwww',
      '...kwkkwww',
      '...kwkrkww',
      '...kwwwwkw',
      '....kwkwkw',
      'b...kkkkkk',
      'bk.kccCkdc',
      'kwkcccCkkd',
      '.kcccCkcCk',
      '..kccCkcck',
      '..kcccCkkd',
      '..kcccccCd',
      '.kcdkccdkc',
      '.kk.kk.kk.',
    ]),
  },
];

/** Il boss di una lezione: dipende dalla sezione (il primo è la rana, poi sempre più ostili). */
export function bossFor(lesson) {
  const tier = Math.min(lesson?.section?.index ?? 0, BOSS_DESIGNS.length - 1);
  return { index: tier, color: BOSS_TIERS[tier], ...BOSS_DESIGNS[tier] };
}

function shade(hex, f) {
  const n = parseInt(hex.slice(1), 16);
  const c = (v) => Math.max(0, Math.min(255, Math.round(v * f))).toString(16).padStart(2, '0');
  return `#${c(n >> 16)}${c((n >> 8) & 255)}${c(n & 255)}`;
}

/** Disegna un boss. color = colore del livello di ostilità. hurt = lampeggia quando viene colpito. */
export function drawBoss(canvas, designIndex, color = BOSS_TIERS[designIndex] || '#4cc94c', scale = 5, { hurt = false } = {}) {
  const d = BOSS_DESIGNS[designIndex % BOSS_DESIGNS.length];
  const W = Math.max(...d.rows.map((r) => r.length));
  canvas.width = W * scale;
  canvas.height = d.rows.length * scale;
  const ctx = canvas.getContext('2d');
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  const pale = color.toLowerCase() === '#f4f1e8';
  const light = pale ? '#f4f1e8' : shade(color, 1.15);
  const dark = pale ? '#a9a6c0' : shade(color, 0.7);
  const flash = pale ? '#ff8a9a' : '#ffffff';
  const map = { c: hurt ? flash : light, C: hurt ? '#ffd0d6' : dark };
  d.rows.forEach((row, y) =>
    [...row].forEach((ch, x) => {
      if (ch === '.') return;
      ctx.fillStyle = map[ch] || PAL[ch] || '#000';
      ctx.fillRect(x * scale, y * scale, scale, scale);
    }),
  );
  return d;
}
