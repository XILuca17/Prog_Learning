// Personaggio pixel personalizzabile (16x18), composto a strati.
import { PAL } from './sprites.js';

export const SKINS = ['#ffd9b8', '#f2b98b', '#c98a5b', '#8d5634', '#5c3a22'];
export const HAIR_COLORS = ['#3a2416', '#7a4a22', '#e8b84a', '#d0442f', '#2b2b38', '#8f63d9', '#3fb4a6'];
export const SHIRTS = ['#3166d6', '#e0475b', '#2f9e55', '#f28c38', '#6a3ab2', '#2b2b38', '#e9c46a'];
export const HAIR_STYLES = ['Corti', 'Ciuffo', 'Lunghi', 'Spettinati', 'Rasati'];
export const HATS = { nessuno: 'Nessuno', berretto: 'Berretto', fascia: 'Fascia da ninja', cuffie: 'Cuffie chiptune', cilindro: 'Cilindro', mago: 'Cappello da mago', corona: 'Corona pixel' };
export const ACCS = { nessuno: 'Nessuno', occhiali: 'Occhiali', 'occhiali-sole': 'Occhiali da sole', sciarpa: 'Sciarpa', mantello: 'Mantello' };

// s=pelle, h=capelli, t=maglia, k=contorno, w=bianco, e=occhi, m=bocca, p=pantaloni, f=scarpe
const BASE = [
  '................',
  '................',
  '................',
  '.....kkkkkk.....',
  '....kssssssk....',
  '....kssssssk....',
  '....ksessesk....',
  '....kssssssk....',
  '....kssmmssk....',
  '.....kssssk.....',
  '....kttttttk....',
  '...kttttttttk...',
  '...ksttttttsk...',
  '...ksttttttsk...',
  '....kppppppk....',
  '....kppkkppk....',
  '...kffk..kffk...',
  '...kkkk..kkkk...',
];

const HAIR = [
  // Corti
  ['....hhhhhh......', '...hhhhhhhh.....', '...hh......h....'],
  // Ciuffo
  ['......hhhh......', '....hhhhhhhh....', '...hhhhhh..h....'],
  // Lunghi
  ['....hhhhhh......', '...hhhhhhhh.....', '...h........h...', '...h........h...', '...h........h...', '...h........h...'],
  // Spettinati
  ['...h.hh.hh.h....', '...hhhhhhhhh....', '...hh.hh.hhh....'],
  // Rasati
  ['................', '....hhhhhh......', '................'],
];

const HAT_ART = {
  berretto: { rows: ['.....RRRRRR.....', '....RRRRRRRRR...', '....RRRRRRRRRRR.'], start: 1, color: { R: '#e0475b' } },
  fascia: { rows: ['................', '................', '...KKKKKKKKKKKK.'], start: 3, color: { K: '#2b2b38' } },
  cuffie: { rows: ['....dddddddd....', '...d........d...', '..bd........db..', '..bd........db..'], start: 2, color: { d: '#4b5170', b: '#5cc8ff' } },
  cilindro: { rows: ['.....kkkkkk.....', '.....kkkkkk.....', '.....kkkkkk.....', '.....kRRRRk.....', '...kkkkkkkkkk...'], start: 0, color: { R: '#e0475b' } },
  mago: { rows: ['........P.......', '.......PPP......', '......PPyPP.....', '.....PPPPPPP....', '...PPPPPPPPPPP..'], start: 0, color: { P: '#6a3ab2', y: '#ffd35c' } },
  corona: { rows: ['....y..y..y.....', '....yy.yy.yy....', '....yyyyyyyy....', '....yryyyyby....'], start: 0, color: { y: '#ffd35c', r: '#e0475b', b: '#5cc8ff' } },
};

const ACC_ART = {
  occhiali: { rows: ['...kkkkkkkk.....', '....kwk.kwk.....'], start: 6, color: { w: '#bfe8ff' } },
  'occhiali-sole': { rows: ['...kkkkkkkk.....', '....kkk.kkk.....'], start: 6, color: {} },
  sciarpa: { rows: ['....rrrrrrr.....', '.........rr.....'], start: 9, color: { r: '#e0475b' } },
  mantello: { rows: ['..RR........RR..', '..RR........RR..', '..RR........RR..', '..RR........RR..', '...R........R...'], start: 10, color: { R: '#9c2a3f' } },
};

export function drawAvatar(canvas, a, scale = 6) {
  const W = 16;
  const H = 18;
  canvas.width = W * scale;
  canvas.height = H * scale;
  const ctx = canvas.getContext('2d');
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  const colors = {
    k: PAL.k,
    s: SKINS[a.skin % SKINS.length],
    h: HAIR_COLORS[a.hairColor % HAIR_COLORS.length],
    t: SHIRTS[a.shirt % SHIRTS.length],
    e: PAL.k,
    m: '#b5525e',
    p: '#2b2b48',
    f: '#6b3d22',
    w: PAL.w,
  };
  const put = (x, y, c) => {
    if (!c) return;
    ctx.fillStyle = c;
    ctx.fillRect(x * scale, y * scale, scale, scale);
  };
  const layer = (rows, startY, map) =>
    rows.forEach((row, dy) => [...row].forEach((ch, x) => ch !== '.' && put(x, startY + dy, map[ch] || colors[ch] || PAL[ch])));

  if (a.acc === 'mantello') layer(ACC_ART.mantello.rows, ACC_ART.mantello.start, ACC_ART.mantello.color);
  layer(BASE, 0, {});
  const hairRows = HAIR[a.hair % HAIR.length];
  if (a.hat === 'nessuno' || a.hat === 'cuffie' || a.hat === 'fascia') layer(hairRows, 2, {});
  else layer(hairRows.slice(2), 4, {});
  if (a.acc && a.acc !== 'nessuno' && a.acc !== 'mantello') {
    const acc = ACC_ART[a.acc];
    if (acc) layer(acc.rows, acc.start, acc.color);
  }
  const hat = HAT_ART[a.hat];
  if (hat) layer(hat.rows, hat.start, hat.color);
}

export function avatarCanvas(a, scale = 6, cls = 'avatar') {
  const c = document.createElement('canvas');
  c.className = cls;
  c.setAttribute('role', 'img');
  c.setAttribute('aria-label', 'Il tuo personaggio');
  drawAvatar(c, a, scale);
  return c;
}
