// Boss in pixel art originale (20x18). c/C = colore del mondo (chiaro/scuro).
import { PAL } from './sprites.js';

export const BOSS_DESIGNS = [
  {
    id: 'slime',
    name: 'Re Slime',
    rows: [
      '.......y.y.y........',
      '.......yyyyy........',
      '.......yryby........',
      '.....kkkkkkkkk......',
      '...kkcccccccccckk...',
      '..kcccccccccccccck..',
      '.kcccwwccccccwwccck.',
      '.kcccwkccccccwkccck.',
      'kcccccccccccccccccck',
      'kccccckkkkkkkkccccck',
      'kccccckrrrrrrkccccck',
      'kcccccckkkkkkcccccck',
      'kCccccccccccccccccCk',
      'kCCccccccccccccccCCk',
      'kCCCCccccccccccCCCCk',
      '.kCCCCCCCCCCCCCCCCk.',
      '..kkkkkkkkkkkkkkkk..',
      '....................',
    ],
  },
  {
    id: 'drago',
    name: 'Drago del Bug',
    rows: [
      '......k.....k.......',
      '.....kck...kck......',
      '....kcccckkccck.....',
      '...kcccccccccck.....',
      '..kccwkcccwkccck....',
      '..kccwwcccwwcccck...',
      '.kccccccccccccccck..',
      'kwkwkcccccccccccck..',
      'kccccccccCCccccck.kk',
      '.kkkkkcccCCcccck.kck',
      '....kcccccccccck.kck',
      '...kcccyyyyyccccckk.',
      '..kCcccyyyyycccCk...',
      '..kCCccyyyyyccCCk...',
      '...kCCcccccccCCk....',
      '...kcck.....kcck....',
      '..kkkkk.....kkkkk...',
      '....................',
    ],
  },
  {
    id: 'golem',
    name: 'Golem di Pietra',
    rows: [
      '.....kkkkkkkkkk.....',
      '....kccccccccccck...',
      '....kcyykccckyyck...',
      '....kcccccccccccck..',
      '....kcckkkkkkkkcck..',
      '.kkkkkccccccccccckkk',
      'kCCCkccccCCcccccckCk',
      'kCCCkccCCccCCcccckCk',
      'kCCCkcccccccccCccckk',
      'kCCCkccCcccccccccck.',
      '.kkkkcccccCCcccccck.',
      '.....kccccccccccck..',
      '.....kCCCk...kCCCk..',
      '.....kCCCk...kCCCk..',
      '....kCCCCk...kCCCCk.',
      '....kkkkkk...kkkkkk.',
      '....................',
      '....................',
    ],
  },
  {
    id: 'fantasma',
    name: 'Fantasma del Null',
    rows: [
      '......kkkkkkk.......',
      '....kkcccccccckk....',
      '...kcccccccccccck...',
      '..kcccccccccccccck..',
      '..kccwwwccccwwwcck..',
      '..kccwkwccccwkwcck..',
      '.kccccccccccccccccck',
      '.kcccccckkkkkcccccck',
      '.kccccckrrrrrkccccck',
      '.kcccccckkkkkcccccck',
      '.kCcccccccccccccccCk',
      '.kCCcccccccccccccCCk',
      '.kCCCcccccccccccCCCk',
      '.kCkCCCcckcccCCCkCk.',
      '.kk.kCck.k.kcCk.kk..',
      '.....kk.....kk......',
      '....................',
      '....................',
    ],
  },
  {
    id: 'robot',
    name: 'Robot Compilatore',
    rows: [
      '.........kk.........',
      '.........ry.........',
      '......kkkkkkkk......',
      '.....kccccccccck....',
      '.....kcwwccccwwck...',
      '.....kcwkccccwkck...',
      '.....kcccccccccck...',
      '.....kckyykyykyck...',
      '......kkkkkkkkkk....',
      '..kkkkccccccccccckk.',
      '.kCCkcccgggggggcckCk',
      '.kCCkccgyrgybgcckCCk',
      '.kCCkccgggggggcckCCk',
      '.kkkkcccccccccccckkk',
      '.....kCCCk..kCCCk...',
      '.....kCCCk..kCCCk...',
      '....kkkkkk..kkkkkk..',
      '....................',
    ],
  },
];

function shade(hex, f) {
  const n = parseInt(hex.slice(1), 16);
  const c = (v) => Math.max(0, Math.min(255, Math.round(v * f))).toString(16).padStart(2, '0');
  return `#${c(n >> 16)}${c((n >> 8) & 255)}${c(n & 255)}`;
}

/** Disegna un boss. color = colore del mondo. hurt = lampeggia in bianco. */
export function drawBoss(canvas, designIndex, color = '#7ee07a', scale = 5, { hurt = false } = {}) {
  const d = BOSS_DESIGNS[designIndex % BOSS_DESIGNS.length];
  const W = Math.max(...d.rows.map((r) => r.length));
  canvas.width = W * scale;
  canvas.height = d.rows.length * scale;
  const ctx = canvas.getContext('2d');
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  const light = shade(color, 1.25);
  const map = { c: hurt ? '#ffffff' : light, C: hurt ? '#ffd0d6' : shade(color, 0.75), g: '#9aa0b8', b: PAL.b };
  d.rows.forEach((row, y) =>
    [...row].forEach((ch, x) => {
      if (ch === '.') return;
      ctx.fillStyle = map[ch] || PAL[ch] || '#000';
      ctx.fillRect(x * scale, y * scale, scale, scale);
    }),
  );
  return d;
}
