// Caricamento dei contenuti (mondi e livelli) dai file in /content.
import { parseLesson } from './lesson-parser.js';

const BASE = new URL((import.meta.env.BASE_URL || '/') + 'content/', location.href).href;
let worldsPromise = null;
const lessonCache = new Map();

async function getText(path) {
  const r = await fetch(BASE + path);
  if (!r.ok) throw new Error(`Contenuto non trovato: ${path}`);
  return r.text();
}

/**
 * Un mondo è diviso in sezioni, ognuna con i suoi livelli e il suo boss.
 * Formato vecchio (levels + boss) = una sola sezione. Le chiavi dei livelli restano
 * "mondo/numero" progressivo, così i progressi salvati restano validi.
 */
export function normalizeWorld(id, w) {
  const sections = w.sections || [{ title: w.sectionTitle || 'Le basi', levels: w.levels || [], boss: w.boss }];
  w.id = id;
  w.levelFiles = [];
  w.bossIndexes = new Set();
  w.sectionOf = [];
  w.sections = sections.map((s, si) => {
    const start = w.levelFiles.length + 1;
    for (const f of s.levels) {
      w.levelFiles.push(f);
      w.sectionOf.push(si);
    }
    if (s.boss) {
      w.levelFiles.push(s.boss);
      w.sectionOf.push(si);
      w.bossIndexes.add(w.levelFiles.length);
    }
    return { ...s, index: si, start, end: w.levelFiles.length };
  });
  w.levelKeys = w.levelFiles.map((_, i) => `${id}/${i + 1}`);
  return w;
}

export function loadWorlds() {
  if (!worldsPromise) {
    worldsPromise = (async () => {
      const index = JSON.parse(await getText('index.json'));
      const worlds = await Promise.all(
        index.worlds.map(async (id) => {
          let w;
          try {
            w = JSON.parse(await getText(`${id}/world.json`));
          } catch (e) {
            console.warn(`Mondo ${id} non caricato:`, e.message);
            return null;
          }
          return normalizeWorld(id, w);
        }),
      );
      return worlds.filter(Boolean);
    })();
    worldsPromise.catch(() => (worldsPromise = null));
  }
  return worldsPromise;
}

export async function getWorld(id) {
  return (await loadWorlds()).find((w) => w.id === id);
}

/** n è 1-based; l'ultimo livello è il boss (se presente). */
export async function loadLesson(worldId, n) {
  const key = `${worldId}/${n}`;
  if (lessonCache.has(key)) return lessonCache.get(key);
  const p = (async () => {
    const w = await getWorld(worldId);
    if (!w) throw new Error(`Mondo sconosciuto: ${worldId}`);
    const file = w.levelFiles[n - 1];
    if (!file) throw new Error(`Livello inesistente: ${key}`);
    const lesson = parseLesson(await getText(`${worldId}/${file}`), { id: key, world: worldId });
    lesson.key = key;
    lesson.n = n;
    lesson.isBoss = w.bossIndexes.has(n);
    lesson.section = w.sections[w.sectionOf[n - 1]];
    lesson.isFinalBoss = lesson.isBoss && n === w.levelFiles.length;
    if (lesson.isBoss) lesson.type = lesson.type === 'code' ? 'boss' : lesson.type;
    return lesson;
  })();
  lessonCache.set(key, p);
  p.catch(() => lessonCache.delete(key));
  return p;
}

/** Tutti gli URL dei contenuti (per salvarli in anticipo e giocare offline). */
export async function contentFileUrls() {
  const worlds = await loadWorlds();
  const urls = [BASE + 'index.json'];
  for (const w of worlds) {
    urls.push(`${BASE}${w.id}/world.json`);
    for (const f of w.levelFiles) urls.push(`${BASE}${w.id}/${f}`);
  }
  return urls;
}
