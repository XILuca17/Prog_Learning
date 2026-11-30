// Pixel art originale disegnata a mano come matrici di caratteri.
// Ogni carattere è un colore della palette; '.' è trasparente.

export const PAL = {
  k: '#14121f', // contorno
  w: '#f4f1e8', // bianco caldo
  g: '#9aa0b8', // grigio
  d: '#4b5170', // grigio scuro
  r: '#e0475b', // rosso
  R: '#9c2a3f', // rosso scuro
  o: '#f28c38', // arancio
  y: '#ffd35c', // giallo
  Y: '#c98f1c', // oro scuro
  l: '#7ee07a', // verde chiaro
  G: '#2f9e55', // verde
  b: '#5cc8ff', // azzurro
  B: '#3166d6', // blu
  p: '#b36bff', // viola
  P: '#6a3ab2', // viola scuro
  n: '#a8653a', // marrone
  N: '#6b3d22', // marrone scuro
  s: '#ffc8a3', // pelle chiara
};

export const SPRITES = {
  heart: [
    '.kk.kk.',
    'krrkrrk',
    'krwrrrk',
    'krrrrRk',
    '.krrRk.',
    '..kRk..',
    '...k...',
  ],
  heartEmpty: [
    '.kk.kk.',
    'kddkddk',
    'kdddddk',
    'kdddddk',
    '.kdddk.',
    '..kdk..',
    '...k...',
  ],
  coin: [
    '..kkk..',
    '.kyyyk.',
    'kywyyYk',
    'kyyYyYk',
    'kyyYyYk',
    '.kYYYk.',
    '..kkk..',
  ],
  star: [
    '...k...',
    '..kyk..',
    'kkkyykk',
    'kyywyyk',
    '.kyyyk.',
    '.kyYyk.',
    'kYk.kYk',
  ],
  starEmpty: [
    '...k...',
    '..kdk..',
    'kkkddkk',
    'kdddddk',
    '.kdddk.',
    '.kdddk.',
    'kdk.kdk',
  ],
  flame: [
    '...k...',
    '..kok..',
    '.koyok.',
    'koyyyok',
    'koywyok',
    'kroyyrk',
    '.kkkkk.',
  ],
  xp: [
    'k.k.kk.',
    'k.k.k.k',
    '.k..kk.',
    'k.k.k..',
    'k.k.k..',
  ],
  lock: [
    '.kkk.',
    'k...k',
    'k...k',
    'kkkkk',
    'kyyyk',
    'kykyk',
    'kkkkk',
  ],
  check: [
    '......k',
    '.....kl',
    'k...klk',
    'lk.klk.',
    'klklk..',
    '.klk...',
    '..k....',
  ],
  castle: [
    'k.k.k...k.k.k',
    'kgkgk...kgkgk',
    'kgggk.k.kgggk',
    'kgdgkkgkkgdgk',
    'kgggggggggggk',
    'kggdggggggdgk',
    'kgggggkgggggk',
    'kggggkNkggggk',
    'kggggkNkggggk',
    'kkkkkkkkkkkkk',
  ],
  flag: [
    'kk....',
    'krrrk.',
    'krrrrk',
    'krrrk.',
    'kk....',
    'k.....',
    'k.....',
  ],
  bug: [
    'k.....k',
    '.k...k.',
    '..kkk..',
    'kkGGGkk',
    '.kGlGk.',
    'kkGGGkk',
    '.kkkkk.',
  ],
  eye: [
    '.kkkkk.',
    'kwwwwwk',
    'kwkBkwk',
    'kwBkBwk',
    'kwkBkwk',
    'kwwwwwk',
    '.kkkkk.',
  ],
  sword: [
    '......k',
    '.....kw',
    '....kwk',
    'k..kwk.',
    '.kkwk..',
    '.kNk...',
    'kk.k...',
  ],
  skull: [
    '.kkkkk.',
    'kwwwwwk',
    'kwkwkwk',
    'kwwwwwk',
    '.kwkwk.',
    '.kkkkk.',
  ],
  globe: [
    '.kkkkk.',
    'kBlBBBk',
    'kllBlBk',
    'kBlllBk',
    'kBBlBBk',
    'kBBBlBk',
    '.kkkkk.',
  ],
  tower: [
    '.k.k.k.',
    '.kgggk.',
    '.kgdgk.',
    '.kgggk.',
    'kgggggk',
    'kggNggk',
    'kkkkkkk',
  ],
  brain: [
    '.kkkkk.',
    'kpppppk',
    'kpPpPpk',
    'kppPppk',
    'kpPpPpk',
    '.kkkkk.',
  ],
  bag: [
    '..kkk..',
    '.k...k.',
    'kkkkkkk',
    'koooook',
    'kooyook',
    'koooook',
    'kkkkkkk',
  ],
  gem: [
    '.kkkkk.',
    'kbwbbBk',
    '.kbbBk.',
    '..kBk..',
    '...k...',
  ],
  moon: [
    '..kkk..',
    '.kyyk..',
    'kyyk...',
    'kyyk...',
    'kyyk...',
    '.kyyk..',
    '..kkk..',
  ],
  boot: [
    '.kkk...',
    '.knk...',
    '.knk...',
    '.knkkk.',
    'knnnnnk',
    'kkkkkkk',
  ],
  stack: [
    'kkkkkkk',
    'kbbbbbk',
    'kkkkkkk',
    'klllllk',
    'kkkkkkk',
    'kyyyyyk',
    'kkkkkkk',
  ],
  bulb: [
    '.kkk.',
    'kyyyk',
    'kywyk',
    'kyyyk',
    '.kyk.',
    '.kgk.',
    '.kkk.',
  ],
  sound: [
    '...k..',
    '..kk.k',
    'kkwk..',
    'kwwk.k',
    'kkwk..',
    '..kk.k',
    '...k..',
  ],
  play: [
    'kk...',
    'klk..',
    'kllk.',
    'klllk',
    'kllk.',
    'klk..',
    'kk...',
  ],
};

const cache = new Map();

export function spriteURL(name, scale = 4) {
  const key = name + '@' + scale;
  if (cache.has(key)) return cache.get(key);
  const rows = SPRITES[name];
  if (!rows) return '';
  const w = Math.max(...rows.map((r) => r.length));
  const h = rows.length;
  const c = document.createElement('canvas');
  c.width = w * scale;
  c.height = h * scale;
  const ctx = c.getContext('2d');
  rows.forEach((row, y) =>
    [...row].forEach((ch, x) => {
      if (ch === '.' || ch === ' ' || !PAL[ch]) return;
      ctx.fillStyle = PAL[ch];
      ctx.fillRect(x * scale, y * scale, scale, scale);
    }),
  );
  const url = c.toDataURL();
  cache.set(key, url);
  return url;
}

export function sprite(name, { size = 20, cls = '', alt = '' } = {}) {
  return `<img class="px ${cls}" src="${spriteURL(name)}" alt="${alt}" style="width:${size}px;height:auto" ${alt ? '' : 'aria-hidden="true"'} draggable="false">`;
}
