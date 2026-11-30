// Genera le icone PNG dell'app (pixel art originale) senza dipendenze.
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const ART = [
  '................',
  '..kkkkkkkkkkkk..',
  '.kggggggggggggk.',
  '.kgbbbbbbbbbbgk.',
  '.kgbybbbbbbbbgk.',
  '.kgbbybbbbbbbgk.',
  '.kgbbbybbbbbbgk.',
  '.kgbbybbbbbbbgk.',
  '.kgbybbbllllbgk.',
  '.kgbbbbbbbbbbgk.',
  '.kggggggggggggk.',
  '..kkkkkkkkkkkk..',
  '......kddk......',
  '....kkddddkk....',
  '....kkkkkkkk....',
  '................',
];
const C = { k: [20, 18, 31], g: [154, 160, 184], b: [21, 20, 42], y: [255, 211, 92], l: [126, 224, 122], d: [75, 81, 112] };
const BG = [21, 20, 42];

function crc32(buf) {
  let c, crc = 0xffffffff;
  for (let n = 0; n < buf.length; n++) {
    c = (crc ^ buf[n]) & 0xff;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    crc = (crc >>> 8) ^ c;
  }
  return (crc ^ 0xffffffff) >>> 0;
}
function chunk(type, data) {
  const len = Buffer.alloc(4);
  len.writeUInt32BE(data.length);
  const td = Buffer.concat([Buffer.from(type), data]);
  const crc = Buffer.alloc(4);
  crc.writeUInt32BE(crc32(td));
  return Buffer.concat([len, td, crc]);
}
function png(size, pad) {
  const inner = size - pad * 2;
  const s = inner / 16;
  const raw = Buffer.alloc((size * 3 + 1) * size);
  for (let y = 0; y < size; y++) {
    raw[y * (size * 3 + 1)] = 0;
    for (let x = 0; x < size; x++) {
      let col = BG;
      const ax = Math.floor((x - pad) / s), ay = Math.floor((y - pad) / s);
      if (ax >= 0 && ay >= 0 && ax < 16 && ay < 16) {
        const ch = ART[ay][ax];
        if (C[ch]) col = C[ch];
      }
      const o = y * (size * 3 + 1) + 1 + x * 3;
      raw[o] = col[0]; raw[o + 1] = col[1]; raw[o + 2] = col[2];
    }
  }
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(size, 0); ihdr.writeUInt32BE(size, 4);
  ihdr[8] = 8; ihdr[9] = 2; ihdr[10] = 0; ihdr[11] = 0; ihdr[12] = 0;
  return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', ihdr), chunk('IDAT', zlib.deflateSync(raw)), chunk('IEND', Buffer.alloc(0))]);
}
const dir = path.join(root, 'public', 'icons');
fs.mkdirSync(dir, { recursive: true });
fs.writeFileSync(path.join(dir, 'icon-192.png'), png(192, 16));
fs.writeFileSync(path.join(dir, 'icon-512.png'), png(512, 32));
fs.writeFileSync(path.join(dir, 'icon-maskable-512.png'), png(512, 96));
