// Personaggio pixel personalizzabile (16x18), composto a strati, con pose animabili.
// Tutta la grafica è originale, disegnata come matrici di caratteri.
import { PAL } from './sprites.js';

export const SKINS = ['#ffd9b8', '#f2b98b', '#c98a5b', '#8d5634', '#5c3a22'];
export const HAIR_COLORS = ['#3a2416', '#7a4a22', '#e8b84a', '#d0442f', '#2b2b38', '#8f63d9', '#3fb4a6', '#f4f1e8', '#ff8fd0'];
export const SHIRTS = ['#3166d6', '#e0475b', '#2f9e55', '#f28c38', '#6a3ab2', '#2b2b38', '#e9c46a', '#3fb4a6', '#f4f1e8', '#ff8fd0'];
export const PANTS = ['#2b2b48', '#3166d6', '#6b3d22', '#4b5170', '#2f6e3a', '#9c2a3f', '#c9b48a'];
export const SHOES = ['#6b3d22', '#14121f', '#e0475b', '#f4f1e8', '#3166d6', '#ffd35c'];
export const HAIR_STYLES = ['Corti', 'Ciuffo', 'Lunghi', 'Spettinati', 'Rasati', 'Codini', 'Cresta'];

// Oggetti acquistabili per "slot". Il nome è mostrato nel profilo e nel negozio.
export const HATS = {
  nessuno: 'Nessuno', berretto: 'Berretto', fascia: 'Fascia da ninja', cuffie: 'Cuffie chiptune', cilindro: 'Cilindro',
  mago: 'Cappello da mago', corona: 'Corona pixel', elmo: 'Elmo del cavaliere', 'cappello-pirata': 'Cappello pirata',
  aureola: 'Aureola di bit', antenne: 'Antenne aliene', fiocco: 'Fiocco', 'casco-spazio': 'Casco spaziale',
};
export const ACCS = {
  nessuno: 'Nessuno', occhiali: 'Occhiali', 'occhiali-sole': 'Occhiali da sole', sciarpa: 'Sciarpa', baffi: 'Baffi',
  benda: 'Benda da pirata', 'visore-vr': 'Visore VR', farfallino: 'Farfallino', guance: 'Guance rosse',
};
export const PATTERNS = { nessuno: 'Tinta unita', strisce: 'Strisce', stella: 'Stella', cuore: 'Cuore', fulmine: 'Fulmine', codice: 'Codice </>', teschio: 'Teschio' };
export const CAPES = { nessuno: 'Nessuno', 'mantello-rosso': 'Mantello rosso', 'mantello-blu': 'Mantello blu', 'mantello-viola': 'Mantello viola', 'mantello-oro': 'Mantello d\'oro' };
const CAPE_COLORS = { 'mantello-rosso': '#9c2a3f', 'mantello-blu': '#3166d6', 'mantello-viola': '#6a3ab2', 'mantello-oro': '#c98f1c' };

// t=maglia, s=pelle, h=capelli, k=contorno, w=bianco, e=occhi, m=bocca, p=pantaloni, f=scarpe
const HEAD = [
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
];

// Corpo per posa (righe 10-17). Alcune pose aggiungono braccia sopra la testa o un'arma.
const BODY = {
  idle: [
    '....kttttttk....', '...kttttttttk...', '...ksttttttsk...', '...ksttttttsk...',
    '....kppppppk....', '....kppkkppk....', '...kffk..kffk...', '...kkkk..kkkk...',
  ],
  walk: [
    '....kttttttk....', '...kttttttttk...', '...ksttttttsk...', '....ktttttts....',
    '....kppppppk....', '...kppk..kppk...', '..kffk....kffk..', '..kkkk....kkkk..',
  ],
  up: [
    '...kttttttttk...', '...kttttttttk...', '....kttttttk....', '....kttttttk....',
    '....kppppppk....', '....kppkkppk....', '...kffk..kffk...', '...kkkk..kkkk...',
  ],
  jump: [
    '...kttttttttk...', '...kttttttttk...', '....kttttttk....', '....kttttttk....',
    '....kppppppk....', '...kppkkkkppk...', '...kffk..kffk...', '...kkk....kkk...',
  ],
  attack: [
    '....kttttttk....', '...kttttttttkkkk', '...ksttttttttts.', '...kstttttttkkk.',
    '....kppppppk....', '...kppk..kppk...', '..kffk....kffk..', '..kkkk....kkkk..',
  ],
};
const ARMS_UP = ['..kk........kk..', '..ks........sk..', '..kt........tk..', '...kt......tk...'];
const SWORD = [
  // spada-parentesi "}" gialla, a destra della mano (colonne 16-19 in modalità larga)
  '.kk.', 'kyyk', '.kyk', '.kyyk', '.kyk', 'kyyk', '.kk.',
];

const HAIR = [
  ['....hhhhhh......', '...hhhhhhhh.....', '...hh......h....'],
  ['......hhhh......', '....hhhhhhhh....', '...hhhhhh..h....'],
  ['....hhhhhh......', '...hhhhhhhh.....', '...h........h...', '...h........h...', '...h........h...', '...h........h...'],
  ['...h.hh.hh.h....', '...hhhhhhhhh....', '...hh.hh.hhh....'],
  ['................', '....hhhhhh......', '................'],
  ['....hhhhhh......', '..hhhhhhhhhh....', '..hh........hh..', '..h..........h..'],
  ['......hh........', '.....hhhh.......', '....hhhhhh......'],
];

const HAT_ART = {
  berretto: { rows: ['.....RRRRRR.....', '....RRRRRRRRR...', '....RRRRRRRRRRR.'], start: 1, color: { R: '#e0475b' } },
  fascia: { rows: ['................', '................', '...KKKKKKKKKKKK.'], start: 3, color: { K: '#2b2b38' } },
  cuffie: { rows: ['....dddddddd....', '...d........d...', '..bd........db..', '..bd........db..'], start: 2, color: { d: '#4b5170', b: '#5cc8ff' } },
  cilindro: { rows: ['.....kkkkkk.....', '.....kkkkkk.....', '.....kkkkkk.....', '.....kRRRRk.....', '...kkkkkkkkkk...'], start: 0, color: { R: '#e0475b' } },
  mago: { rows: ['........P.......', '.......PPP......', '......PPyPP.....', '.....PPPPPPP....', '...PPPPPPPPPPP..'], start: 0, color: { P: '#6a3ab2', y: '#ffd35c' } },
  corona: { rows: ['....y..y..y.....', '....yy.yy.yy....', '....yyyyyyyy....', '....yryyyyby....'], start: 0, color: { y: '#ffd35c', r: '#e0475b', b: '#5cc8ff' } },
  elmo: { rows: ['....gggggggg....', '...gggggggggg...', '...gkkkkkkkkg...', '...g........g...'], start: 2, color: { g: '#9aa0b8' } },
  'cappello-pirata': { rows: ['.....kkkkkk.....', '...kkkkwkkkkk...', '..kkkkkkkkkkkk..'], start: 1, color: { w: '#f4f1e8' } },
  aureola: { rows: ['.....yyyyyy.....', '....y......y....', '.....yyyyyy.....'], start: 0, color: { y: '#ffd35c' } },
  antenne: { rows: ['...l........l...', '....k......k....', '.....k....k.....'], start: 0, color: { l: '#7ee07a' } },
  fiocco: { rows: ['........rr.rr...', '.........rrr....', '........rr.rr...'], start: 2, color: { r: '#ff6b7f' } },
  'casco-spazio': { rows: ['....bbbbbbbb....', '...b........b...', '..b..........b..', '..b..........b..', '..b..........b..', '..b..........b..', '...b........b...', '....bbbbbbbb....'], start: 2, color: { b: '#bfe8ff' } },
};

const ACC_ART = {
  occhiali: { rows: ['...kkkkkkkk.....', '....kwk.kwk.....'], start: 6, color: { w: '#bfe8ff' } },
  'occhiali-sole': { rows: ['...kkkkkkkk.....', '....kkk.kkk.....'], start: 6, color: {} },
  sciarpa: { rows: ['....rrrrrrr.....', '.........rr.....'], start: 9, color: { r: '#e0475b' } },
  baffi: { rows: ['.....kk.kk......'], start: 8, color: {} },
  benda: { rows: ['...kkkkkkkkk....', '.......kkk......'], start: 5, color: {} },
  'visore-vr': { rows: ['...kbbbbbbbk....', '...kbbbbbbbk....'], start: 6, color: { b: '#5cc8ff' } },
  farfallino: { rows: ['......r..r......', '......rrrr......', '......r..r......'], start: 9, color: { r: '#e0475b' } },
  guance: { rows: ['.....r....r.....'], start: 7, color: { r: '#ff8fa0' } },
};

const PATTERN_ART = {
  strisce: { rows: ['................', '....TTTTTTTT....', '................', '....TTTTTTTT....'], start: 10 },
  stella: { rows: ['.......y........', '......yyy.......', '.......y........'], start: 10 },
  cuore: { rows: ['......r.r.......', '......rrr.......', '.......r........'], start: 10 },
  fulmine: { rows: ['........y.......', '.......y........', '......yyy.......', '.......y........'], start: 10 },
  codice: { rows: ['................', '.....w.w.w......', '....w..w..w.....', '.....w...w......'], start: 10 },
  teschio: { rows: ['......www.......', '......kwk.......', '.......w........'], start: 10 },
};

function darker(hex, f = 0.7) {
  const n = parseInt(hex.slice(1), 16);
  const c = (v) => Math.max(0, Math.min(255, Math.round(v * f))).toString(16).padStart(2, '0');
  return `#${c(n >> 16)}${c((n >> 8) & 255)}${c(n & 255)}`;
}

export const DEFAULT_AVATAR = {
  skin: 1, hair: 0, hairColor: 0, shirt: 0, pattern: 'nessuno', pants: 0, shoes: 0,
  hat: 'nessuno', acc: 'nessuno', cape: 'nessuno', pet: 'nessuno', bg: 'nessuno', effect: 'coriandoli', title: 'apprendista',
};

/**
 * Disegna il personaggio. pose: idle | walk | jump | up (braccia alzate) | attack | hurt
 * wide: tela larga 22 colonne (serve per l'attacco con la spada e per le animazioni).
 */
export function drawAvatar(canvas, avatar, scale = 6, { pose = 'idle', wide = false } = {}) {
  const a = { ...DEFAULT_AVATAR, ...avatar };
  const W = wide ? 22 : 16;
  const OX = wide ? 3 : 0;
  const H = 18;
  canvas.width = W * scale;
  canvas.height = H * scale;
  const ctx = canvas.getContext('2d');
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  const shirt = SHIRTS[a.shirt % SHIRTS.length];
  const colors = {
    k: PAL.k,
    s: SKINS[a.skin % SKINS.length],
    h: HAIR_COLORS[a.hairColor % HAIR_COLORS.length],
    t: shirt,
    T: darker(shirt),
    e: PAL.k,
    m: pose === 'hurt' ? '#14121f' : '#b5525e',
    p: PANTS[a.pants % PANTS.length],
    f: SHOES[a.shoes % SHOES.length],
    w: PAL.w,
    y: PAL.y,
    r: PAL.r,
  };
  const put = (x, y, c) => {
    if (!c || x + OX < 0 || x + OX >= W) return;
    ctx.fillStyle = c;
    ctx.fillRect((x + OX) * scale, y * scale, scale, scale);
  };
  const layer = (rows, startY, map = {}, startX = 0) =>
    rows.forEach((row, dy) => [...row].forEach((ch, x) => ch !== '.' && put(startX + x, startY + dy, map[ch] || colors[ch] || PAL[ch])));

  const bodyKey = pose === 'hurt' ? 'idle' : pose === 'up' || pose === 'victory' ? 'up' : BODY[pose] ? pose : 'idle';
  // mantello dietro a tutto
  if (a.cape && a.cape !== 'nessuno') {
    const c = CAPE_COLORS[a.cape] || '#9c2a3f';
    layer(['..CC........CC..', '..CC........CC..', '..CC........CC..', '..CC........CC..', '...C........C...', '...CC......CC...'], 10, { C: c });
  }
  layer(HEAD, 0);
  layer(BODY[bodyKey], 10);
  if (bodyKey === 'up' || bodyKey === 'jump') layer(ARMS_UP, 6);
  if (a.pattern && PATTERN_ART[a.pattern]) layer(PATTERN_ART[a.pattern].rows, PATTERN_ART[a.pattern].start, { T: colors.T });
  const hairRows = HAIR[a.hair % HAIR.length];
  const tallHat = !['nessuno', 'cuffie', 'fascia', 'aureola', 'antenne', 'fiocco', 'casco-spazio'].includes(a.hat);
  if (tallHat) layer(hairRows.slice(2), 4);
  else layer(hairRows, 2);
  if (pose === 'hurt') layer(['....kskssksk....'], 6); // occhi strizzati
  if (a.acc && ACC_ART[a.acc]) layer(ACC_ART[a.acc].rows, ACC_ART[a.acc].start, ACC_ART[a.acc].color);
  const hat = HAT_ART[a.hat];
  if (hat) layer(hat.rows, hat.start, hat.color);
  if (pose === 'attack') layer(SWORD, 8, {}, 15);
}

export function avatarCanvas(a, scale = 6, cls = 'avatar', opts = {}) {
  const c = document.createElement('canvas');
  c.className = cls;
  c.setAttribute('role', 'img');
  c.setAttribute('aria-label', 'Il tuo personaggio');
  drawAvatar(c, a, scale, opts);
  return c;
}

// ---------------- Pet (con abilità: si trovano nelle casse dei boss) ----------------
// Nomi e abilità sono in game/config.js; qui c'è solo il disegno (10x9 pixel).
export const PETS = {
  nessuno: 'Nessuno', bug: 'Bug', scoiattolo: 'Scoiattolo', tartaruga: 'Tartaruga', gufo: 'Gufo', polpo: 'Polpo',
  volpe: 'Volpe', golem: 'Golem', gatto: 'Gatto del debug', draghetto: 'Draghetto', fenice: 'Fenice', unicorno: 'Unicorno',
};
export const PET_ART = {
  bug: { c: { r: '#e0475b', R: '#9c2a3f' }, rows: ['..k....k..', '...k..k...', '..kkkkkk..', '.kwkkkkwk.', 'kkrrrkrrrk', 'krRrrkrRrk', 'krrrrkrrrk', '.krRrkrRk.', 'k.kkkkkk.k'] },
  scoiattolo: { c: { n: '#c97a3e', N: '#7a4520', w: '#f4f1e8' }, rows: ['.kkk...k.k', 'knnnk.knkn', 'knNnk.knnk', 'knnNkknwkk', '.knnkknnnk', '..knknwwk.', '..knnnnnk.', '..kNnnnNk.', '...kk.kk..'] },
  tartaruga: { c: { g: '#4cc94c', G: '#2f7a3c', s: '#c8e6a0' }, rows: ['..........', '...kkkk...', '..kGgGgk..', '.kgGgGgGkk', '.kGgGgGgkw', 'kkkkkkkkkk', 'ksk....sks', '.k......k.', '..........'] },
  gufo: { c: { n: '#a8653a', N: '#6b3d22', y: '#ffd35c' }, rows: ['.k......k.', '.knkkkknk.', 'knnnnnnnnk', 'knwwnnwwnk', 'knwknnkwnk', 'knnnyynnnk', '.kNnnnnNk.', '.kNNnnNNk.', '..yk..ky..'] },
  polpo: { c: { p: '#b36bff', P: '#6a3ab2' }, rows: ['...kkkk...', '..kppppk..', '.kppppppk.', '.kpwkpwkk.', '.kppppppk.', '.kPpPpPpk.', 'kpkpkpkpk.', 'kPkPkPkPk.', '.k.k.k.k..'] },
  volpe: { c: { o: '#f28c38', O: '#b85a1a', w: '#f4f1e8' }, rows: ['k......k..', 'kok...kok.', 'kooookoook', 'kowkoowkok', '.kwwkkwwk.', '..kwwwwk..', '.kooooook.', 'kwkookkook', '.k.k..k.k.'] },
  golem: { c: { g: '#9aa0b8', d: '#4b5170', b: '#5cc8ff' }, rows: ['..kkkkkk..', '.kggggggk.', '.kgbkkbgk.', '.kggddggk.', 'kkkggggkkk', 'kgkdggdkgk', 'kgkggggkgk', '..kdkkdk..', '..kk..kk..'] },
  gatto: { c: { o: '#f28c38', O: '#c96a1f' }, rows: ['k........k', 'kok....kok', 'koookkoook', 'kbbkoobbkk', 'kbwkkkbwkk', '.koookooo.', '.kOooooOk.', '.kokk.kok.', '.kk....kk.'] },
  draghetto: { c: { g: '#e8455a', G: '#9c2a3f', y: '#ffd35c' }, rows: ['..y....y..', '.kgk..kgk.', 'kggggggggk', 'kgwkggwkgk', 'kggggggggk', '.kgyyyygk.', 'kGkggggkGk', '.kGk..kGk.', '.kk....kk.'] },
  fenice: { c: { r: '#e0475b', o: '#f28c38', y: '#ffd35c' }, rows: ['....y.....', '...kyk....', 'k.kooork.k', 'yk.kwkok.y', 'ryk.ookkyr', 'oryk.oyroo', '.orroooro.', '..kyyyyk..', '...yk.yk..'] },
  unicorno: { c: { w: '#f4f1e8', g: '#c8cbe0', p: '#ff8ad8', y: '#ffd35c' }, rows: ['.......y..', '......ky..', '..kkkkwwk.', '.kppwwwkwk', 'kppwwwwwwk', 'kpkwwwwgk.', '..kwwwwk..', '..kwkkwk..', '..kk..kk..'] },
};

export function drawPet(canvas, pet, scale = 4, frame = 0) {
  const art = PET_ART[pet];
  canvas.width = 10 * scale;
  canvas.height = 10 * scale;
  const ctx = canvas.getContext('2d');
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  if (!art) return false;
  const dy = frame % 2;
  art.rows.forEach((row, y) =>
    [...row].forEach((ch, x) => {
      if (ch === '.') return;
      ctx.fillStyle = art.c[ch] || PAL[ch] || '#000';
      ctx.fillRect(x * scale, (y + dy) * scale, scale, scale);
    }),
  );
  return true;
}

export function petCanvas(pet, scale = 4, cls = 'pet') {
  const c = document.createElement('canvas');
  c.className = cls;
  c.setAttribute('aria-hidden', 'true');
  return drawPet(c, pet, scale) ? c : null;
}

// ---------------- Sfondi, effetti e titoli ----------------
export const BACKGROUNDS = { nessuno: 'Notte pixel', foresta: 'Foresta', castello: 'Castello', spazio: 'Spazio', mare: 'Mare', lava: 'Vulcano', tramonto: 'Tramonto', matrice: 'Pioggia di codice' };
export const EFFECTS = { coriandoli: 'Coriandoli', stelle: 'Pioggia di stelle', cuori: 'Cuori', monete: 'Monete d\'oro', fuochi: 'Fuochi d\'artificio', bit: 'Bit 0 e 1' };
export const TITLES = {
  apprendista: { name: 'Apprendista', need: 'gratis' },
  esploratore: { name: 'Esploratore di bit', need: 'LV 3' },
  debugger: { name: 'Cacciatore di bug', need: 'badge Acchiappabug' },
  ammazzaboss: { name: 'Ammazzaboss', need: '5 boss sconfitti' },
  poliglotta: { name: 'Poliglotta', need: 'badge Poliglotta' },
  mago: { name: 'Mago del codice', need: 'LV 10' },
  leggenda: { name: 'Leggenda 8 bit', need: '20 boss sconfitti' },
};
