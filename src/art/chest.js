// Cassa del bottino in pixel art (16x13), colorata secondo la rarità.
import { PAL } from './sprites.js';

const CLOSED = [
  '................',
  '..kkkkkkkkkkkk..',
  '.kcccccccccccck.',
  'kccCcccccccCccck',
  'kccCcccccccCccck',
  'kkkkkkkyykkkkkkk',
  'kCCCCCkyykCCCCCk',
  'kccCcckkkkccCcck',
  'kccCccccccccCcck',
  'kccCccccccccCcck',
  'kCCCCCCCCCCCCCCk',
  '.kkkkkkkkkkkkkk.',
  '................',
];
const OPEN = [
  '..kkkkkkkkkkkk..',
  '.kCCCCCCCCCCCCk.',
  '.kccCcccccCccck.',
  'kkkkkkkkkkkkkkkk',
  'kwwwyywwyywwywwk',
  'kyywwyyyywwyyywk',
  'kCCCCCkyykCCCCCk',
  'kccCcckkkkccCcck',
  'kccCccccccccCcck',
  'kccCccccccccCcck',
  'kCCCCCCCCCCCCCCk',
  '.kkkkkkkkkkkkkk.',
  '................',
];

function shade(hex, f) {
  const n = parseInt(hex.slice(1), 16);
  const c = (v) => Math.max(0, Math.min(255, Math.round(v * f))).toString(16).padStart(2, '0');
  return `#${c(n >> 16)}${c((n >> 8) & 255)}${c(n & 255)}`;
}

const cache = new Map();
export function chestURL(color, open = false, scale = 5) {
  const key = `${color}${open}${scale}`;
  if (cache.has(key)) return cache.get(key);
  const rows = open ? OPEN : CLOSED;
  const c = document.createElement('canvas');
  c.width = 16 * scale;
  c.height = rows.length * scale;
  const ctx = c.getContext('2d');
  const map = { c: color, C: shade(color, 0.65) };
  rows.forEach((row, y) =>
    [...row].forEach((ch, x) => {
      if (ch === '.') return;
      ctx.fillStyle = map[ch] || PAL[ch] || '#000';
      ctx.fillRect(x * scale, y * scale, scale, scale);
    }),
  );
  const url = c.toDataURL();
  cache.set(key, url);
  return url;
}
