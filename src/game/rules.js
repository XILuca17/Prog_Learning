// Regole di gioco pure (senza DOM): XP, PV, punti, serie, ripasso, negozio, badge.
// Tutte le funzioni accettano `now` (ms) per essere testabili. I numeri di bilanciamento sono in config.js.
import { PV, RARITY, RARITIES } from './config.js';
import { claimBossChests, xpMultiplier, pointsMultiplier } from './pets.js';

export { RARITY, RARITIES };
// Versione dei salvataggi: i salvataggi con versione più vecchia vengono azzerati (ripartenza da zero).
export const SAVE_VERSION = 2;
// versione dei contenuti di un mondo: si alza quando i livelli vengono riordinati
export const CONTENT_VERSIONS = { sql: 2, python: 2, javascript: 2, typescript: 2, htmlcss: 2, php: 2, ruby: 2, go: 2, c: 2, cpp: 2, java: 2, csharp: 2, kotlin: 2, rust: 2, bash: 2, swift: 2 };
export const REVIEW_INTERVALS = [1, 2, 4, 7, 15]; // giorni per box Leitner
export const DAY_MS = 86400000;

export function dayKey(now = Date.now()) {
  const d = new Date(now);
  const p = (n) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`;
}

export function addDays(key, n) {
  const [y, m, d] = key.split('-').map(Number);
  return dayKey(new Date(y, m - 1, d + n, 12).getTime());
}

function daysBetween(a, b) {
  const [y1, m1, d1] = a.split('-').map(Number);
  const [y2, m2, d2] = b.split('-').map(Number);
  return Math.round((Date.UTC(y2, m2 - 1, d2) - Date.UTC(y1, m1 - 1, d1)) / DAY_MS);
}

export function newSave(now = Date.now()) {
  return {
    version: SAVE_VERSION,
    createdAt: now,
    profile: {
      name: 'Pixel',
      avatar: {
        skin: 1, hair: 0, hairColor: 0, shirt: 0, pattern: 'nessuno', pants: 0, shoes: 0,
        hat: 'nessuno', acc: 'nessuno', cape: 'nessuno', pet: 'nessuno', // pet = pet attivo (con abilità)
        bg: 'nessuno', effect: 'coriandoli', title: 'apprendista',
      },
      owned: ['nessuno'],
    },
    xp: 0,
    wallet: 200, // punti spendibili nel negozio
    pv: PV.max, // punti vita del personaggio fuori dalle boss fight
    fight: null, // boss fight in corso: { key, pv, shieldUsed, reviveUsed, uses }
    pets: { owned: {}, fragments: 0 },
    boosts: [],
    chestsClaimed: {},
    chestPity: {},
    petUses: {},
    cleanStreak: 0,
    contentVersions: { sql: 2, python: 2, javascript: 2, typescript: 2, htmlcss: 2, php: 2, ruby: 2, go: 2, c: 2, cpp: 2, java: 2, csharp: 2, kotlin: 2, rust: 2, bash: 2, swift: 2 },
    streak: { current: 0, best: 0, lastDay: null },
    levels: {},
    bossProgress: {},
    drafts: {},
    review: {},
    badges: {},
    stats: { checks: 0, passes: 0, fails: 0, reviewsDone: 0, byType: {}, purchases: 0 },
    settings: { sound: true, music: false, animations: true, fontSize: 15, volume: 0.6, uiScale: 1, tutorialDone: false, runnerUrl: '', runnerToken: '' },
  };
}

/** Unisce un salvataggio (es. importato) con i valori predefiniti, per compatibilità futura. */
export function migrateSave(raw, now = Date.now()) {
  const base = newSave(now);
  if (!raw || typeof raw !== 'object') return base;
  // salvataggi precedenti alla versione 2: si riparte tutti da zero
  if ((raw.version || 1) < SAVE_VERSION) return base;
  const out = { ...base, ...raw };
  out.profile = { ...base.profile, ...(raw.profile || {}) };
  out.profile.avatar = { ...base.profile.avatar, ...((raw.profile || {}).avatar || {}) };
  if (!Array.isArray(out.profile.owned)) out.profile.owned = ['nessuno'];
  out.streak = { ...base.streak, ...(raw.streak || {}) };
  out.stats = { ...base.stats, ...(raw.stats || {}) };
  out.stats.byType = { ...(raw.stats?.byType || {}) };
  out.settings = { ...base.settings, ...(raw.settings || {}) };
  out.pets = { owned: { ...(raw.pets?.owned || {}) }, fragments: Number(raw.pets?.fragments) || 0 };
  for (const k of ['levels', 'drafts', 'review', 'badges', 'bossProgress', 'chestsClaimed', 'chestPity', 'petUses']) out[k] = { ...(raw[k] || {}) };
  out.boosts = Array.isArray(raw.boosts) ? raw.boosts.filter((b) => b && b.until > now) : [];
  out.pv = Math.max(0, Math.min(PV.max, Number.isFinite(raw.pv) ? raw.pv : PV.max));
  if (typeof out.wallet !== 'number') out.wallet = 0;
  delete out.hearts;
  delete out.coins;
  // mondi riscritti con un ordine dei livelli diverso: i loro vecchi progressi si azzerano (una volta sola)
  out.contentVersions = { ...(raw.contentVersions || {}) };
  for (const [world, v] of Object.entries(CONTENT_VERSIONS)) {
    if ((out.contentVersions[world] || 1) >= v) continue;
    for (const k of ['levels', 'drafts', 'bossProgress', 'chestsClaimed', 'petUses', 'review'])
      for (const key of Object.keys(out[k])) if (key.startsWith(world + '/')) delete out[k][key];
    if (out.fight?.key?.startsWith(world + '/')) out.fight = null;
    out.contentVersions[world] = v;
  }
  out.version = SAVE_VERSION;
  return out;
}

export function validateImport(obj) {
  if (!obj || typeof obj !== 'object') return 'Il file non contiene un salvataggio valido.';
  if (obj.app !== 'pixelcode') return 'Questo file non sembra un salvataggio di PixelCode.';
  if (!obj.save || typeof obj.save !== 'object') return 'Salvataggio mancante nel file.';
  if (typeof obj.save.xp !== 'number' || typeof obj.save.levels !== 'object') return 'Salvataggio danneggiato.';
  if ((obj.save.version || 1) < SAVE_VERSION) return 'Questo salvataggio è di una versione precedente: con l\'aggiornamento tutti i progressi sono ripartiti da zero.';
  return null;
}

// ---------- Livello giocatore ----------
export function playerLevel(xp) {
  return Math.floor(Math.sqrt(Math.max(0, xp) / 40)) + 1;
}
export function xpForLevel(level) {
  return (level - 1) * (level - 1) * 40;
}

// ---------- Serie giornaliera ----------
export function touchStreak(save, now = Date.now()) {
  const today = dayKey(now);
  const s = save.streak;
  if (s.lastDay === today) return { extended: false, current: s.current };
  if (s.lastDay && daysBetween(s.lastDay, today) === 1) s.current += 1;
  else s.current = 1;
  s.lastDay = today;
  s.best = Math.max(s.best, s.current);
  return { extended: true, current: s.current };
}

/** La serie visibile: se l'ultimo giorno è prima di ieri, è persa. */
export function liveStreak(save, now = Date.now()) {
  const s = save.streak;
  if (!s.lastDay) return 0;
  const gap = daysBetween(s.lastDay, dayKey(now));
  return gap <= 1 ? s.current : 0;
}

// ---------- Ripasso (Leitner) ----------
export function scheduleMistake(save, key, now = Date.now()) {
  const r = save.review[key] || { box: 0, misses: 0 };
  r.box = 0;
  r.misses = (r.misses || 0) + 1;
  r.due = addDays(dayKey(now), 1);
  save.review[key] = r;
}

export function reviewSuccess(save, key, now = Date.now()) {
  const r = save.review[key];
  if (!r) return 'none';
  r.box += 1;
  if (r.box >= REVIEW_INTERVALS.length) {
    delete save.review[key];
    return 'mastered';
  }
  r.due = addDays(dayKey(now), REVIEW_INTERVALS[r.box]);
  return 'scheduled';
}

export function dueReviews(save, now = Date.now()) {
  const today = dayKey(now);
  return Object.entries(save.review)
    .filter(([, r]) => r.due <= today)
    .sort((a, b) => (a[1].due < b[1].due ? -1 : 1))
    .map(([key, r]) => ({ key, ...r }));
}

// ---------- Ricompense ----------
export function starsFor({ attempts, hintsUsed, solutionSeen }) {
  if (solutionSeen) return 1;
  if (attempts <= 1 && hintsUsed === 0) return 3;
  if (attempts <= 3 && hintsUsed <= 1) return 2;
  return 1;
}

/**
 * Registra il completamento di un livello e restituisce le ricompense.
 * ctx: { key, type, baseXp, attempts, hintsUsed, solutionSeen, isReview, difficulty }
 */
export function completeLevel(save, ctx, now = Date.now(), rng = Math.random) {
  const prev = save.levels[ctx.key];
  const stars = starsFor(ctx);
  const first = !prev || !prev.done;
  let xp = 0;
  if (first) {
    xp = ctx.solutionSeen ? Math.round(ctx.baseXp / 2) : ctx.baseXp + (stars === 3 ? 10 : 0);
  } else if (stars > (prev.stars || 0)) {
    xp = 5 * (stars - (prev.stars || 0));
  } else {
    xp = 2;
  }
  if (ctx.isReview) xp += 5;
  xp = Math.round(xp * xpMultiplier(save, now)); // boost a tempo e Polpo
  const streak = touchStreak(save, now);
  save.xp += xp;
  save.levels[ctx.key] = {
    done: true,
    stars: Math.max(stars, prev?.stars || 0),
    attempts: (prev?.attempts || 0) + ctx.attempts,
    hintsUsed: Math.max(prev?.hintsUsed || 0, ctx.hintsUsed),
    type: ctx.type,
    completedAt: prev?.completedAt || now,
    lastAt: now,
  };
  save.stats.passes += 1;
  save.stats.byType[ctx.type] = (save.stats.byType[ctx.type] || 0) + (first ? 1 : 0);
  // Punti: si accumulano nei livelli (danno potenza contro il boss) e si spendono nel negozio.
  const points = ctx.solutionSeen ? 50 : stars * 100 + (ctx.hintsUsed === 0 ? 50 : 0) + (ctx.type === 'boss' ? 300 : 0);
  const prevBest = prev?.points || 0;
  save.levels[ctx.key].points = Math.max(points, prevBest);
  // nel portafoglio va solo il miglioramento (rifare un livello già perfetto non "stampa" punti)
  let earned = Math.max(0, points - prevBest);
  if (ctx.isReview) earned += 50;
  if (streak.extended && streak.current > 1) earned += Math.min(200, streak.current * 20);
  if (!first && earned === 0) earned = 10;
  earned = Math.round(earned * pointsMultiplier(save)); // Scoiattolo
  save.wallet = (save.wallet || 0) + earned;
  // prima vittoria contro un boss: una cassa di cosmetici e una di pet
  const chests = ctx.type === 'boss' ? claimBossChests(save, ctx.key, ctx.difficulty || 'facile', SHOP, rng, now) : [];
  if (save.petUses) delete save.petUses[ctx.key];
  return { xp, stars, first, streak, points, earned, chests };
}

/** Somma dei punti dei livelli normali di una sezione (la "potenza" dell'eroe contro il boss). */
export function sectionPower(save, world, section) {
  if (!section) return 0;
  let tot = 0;
  for (let n = section.start; n <= section.end; n++) {
    if (world.bossIndexes?.has(n)) continue;
    tot += save.levels[`${world.id}/${n}`]?.points || 0;
  }
  return tot;
}

export function totalPoints(save) {
  return Object.values(save.levels).reduce((t, l) => t + (l.points || 0), 0);
}

export function bossesDefeated(save) {
  return Object.values(save.levels).filter((l) => l.done && l.type === 'boss').length;
}

// ---------- Negozio ----------
// Categorie del negozio. "unlock" = condizione per poterlo comprare/usare.
export const SHOP_CATEGORIES = {
  hat: 'Cappelli', acc: 'Accessori', pattern: 'Fantasie', cape: 'Mantelli', bg: 'Sfondi', effect: 'Effetti vittoria', title: 'Titoli',
};

const SHOP_BASE = [
  // Cappelli
  { id: 'berretto', slot: 'hat', name: 'Berretto', price: 30 },
  { id: 'fascia', slot: 'hat', name: 'Fascia da ninja', price: 40 },
  { id: 'fiocco', slot: 'hat', name: 'Fiocco', price: 40 },
  { id: 'cuffie', slot: 'hat', name: 'Cuffie chiptune', price: 60 },
  { id: 'antenne', slot: 'hat', name: 'Antenne aliene', price: 70 },
  { id: 'cilindro', slot: 'hat', name: 'Cilindro', price: 80 },
  { id: 'cappello-pirata', slot: 'hat', name: 'Cappello pirata', price: 100 },
  { id: 'mago', slot: 'hat', name: 'Cappello da mago', price: 120 },
  { id: 'elmo', slot: 'hat', name: 'Elmo del cavaliere', price: 150, unlock: { bosses: 1 } },
  { id: 'casco-spazio', slot: 'hat', name: 'Casco spaziale', price: 180, unlock: { level: 5 } },
  { id: 'aureola', slot: 'hat', name: 'Aureola di bit', price: 200, unlock: { stars3: 15 } },
  { id: 'corona', slot: 'hat', name: 'Corona pixel', price: 250, unlock: { bosses: 3 } },
  // Accessori
  { id: 'occhiali', slot: 'acc', name: 'Occhiali', price: 35 },
  { id: 'guance', slot: 'acc', name: 'Guance rosse', price: 25 },
  { id: 'baffi', slot: 'acc', name: 'Baffi', price: 40 },
  { id: 'farfallino', slot: 'acc', name: 'Farfallino', price: 50 },
  { id: 'sciarpa', slot: 'acc', name: 'Sciarpa', price: 50 },
  { id: 'occhiali-sole', slot: 'acc', name: 'Occhiali da sole', price: 70 },
  { id: 'benda', slot: 'acc', name: 'Benda da pirata', price: 80 },
  { id: 'visore-vr', slot: 'acc', name: 'Visore VR', price: 160, unlock: { level: 6 } },
  // Fantasie della maglia
  { id: 'strisce', slot: 'pattern', name: 'Strisce', price: 30 },
  { id: 'stella', slot: 'pattern', name: 'Stella', price: 40 },
  { id: 'cuore', slot: 'pattern', name: 'Cuore', price: 40 },
  { id: 'fulmine', slot: 'pattern', name: 'Fulmine', price: 60 },
  { id: 'codice', slot: 'pattern', name: 'Codice </>', price: 80 },
  { id: 'teschio', slot: 'pattern', name: 'Teschio', price: 100, unlock: { bosses: 2 } },
  // Mantelli
  { id: 'mantello-rosso', slot: 'cape', name: 'Mantello rosso', price: 150 },
  { id: 'mantello-blu', slot: 'cape', name: 'Mantello blu', price: 150 },
  { id: 'mantello-viola', slot: 'cape', name: 'Mantello viola', price: 180, unlock: { bosses: 2 } },
  { id: 'mantello-oro', slot: 'cape', name: 'Mantello d\'oro', price: 400, unlock: { bosses: 8 } },
  // Sfondi
  { id: 'foresta', slot: 'bg', name: 'Foresta', price: 60 },
  { id: 'mare', slot: 'bg', name: 'Mare', price: 60 },
  { id: 'castello', slot: 'bg', name: 'Castello', price: 90 },
  { id: 'tramonto', slot: 'bg', name: 'Tramonto', price: 90 },
  { id: 'matrice', slot: 'bg', name: 'Pioggia di codice', price: 120, unlock: { level: 4 } },
  { id: 'spazio', slot: 'bg', name: 'Spazio', price: 150, unlock: { bosses: 2 } },
  { id: 'lava', slot: 'bg', name: 'Vulcano', price: 180, unlock: { bosses: 5 } },
  // Effetti di vittoria
  { id: 'stelle', slot: 'effect', name: 'Pioggia di stelle', price: 60 },
  { id: 'cuori', slot: 'effect', name: 'Cuori', price: 60 },
  { id: 'bit', slot: 'effect', name: 'Bit 0 e 1', price: 80 },
  { id: 'monete', slot: 'effect', name: 'Monete d\'oro', price: 120, unlock: { level: 5 } },
  { id: 'fuochi', slot: 'effect', name: 'Fuochi d\'artificio', price: 150, unlock: { bosses: 3 } },
  // Titoli (gratis, si sbloccano giocando)
  { id: 'esploratore', slot: 'title', name: 'Esploratore di bit', price: 0, unlock: { level: 3 } },
  { id: 'debugger', slot: 'title', name: 'Cacciatore di bug', price: 0, unlock: { badge: 'debugger' } },
  { id: 'ammazzaboss', slot: 'title', name: 'Ammazzaboss', price: 0, unlock: { bosses: 5 } },
  { id: 'poliglotta', slot: 'title', name: 'Poliglotta', price: 0, unlock: { badge: 'poliglotta' } },
  { id: 'mago-codice', slot: 'title', name: 'Mago del codice', price: 0, unlock: { level: 10 } },
  { id: 'leggenda', slot: 'title', name: 'Leggenda 8 bit', price: 0, unlock: { bosses: 20 } },
  // Titoli che si trovano SOLO nelle casse dei boss
  { id: 'raccoglitore', slot: 'title', name: 'Raccoglitore', chestOnly: true, rarity: 'comune' },
  { id: 'cacciatore-tesori', slot: 'title', name: 'Cacciatore di tesori', chestOnly: true, rarity: 'raro' },
  { id: 'collezionista', slot: 'title', name: 'Collezionista', chestOnly: true, rarity: 'epico' },
  { id: 'signore-forzieri', slot: 'title', name: 'Signore dei forzieri', chestOnly: true, rarity: 'leggendario' },
];

// ---------- Rarità dei cosmetici ----------
function rarityFromPrice(p) {
  if (p <= 60) return 'comune';
  if (p <= 150) return 'raro';
  if (p <= 250) return 'epico';
  return 'leggendario';
}

// I prezzi sono in punti (quelli che guadagni nei livelli).
export const SHOP = SHOP_BASE.map((i) => ({
  ...i,
  price: i.chestOnly ? null : i.price * 10,
  rarity: i.rarity || (i.price ? rarityFromPrice(i.price) : null),
}));

export const TITLE_NAMES = { apprendista: 'Apprendista', ...Object.fromEntries(SHOP.filter((i) => i.slot === 'title').map((i) => [i.id, i.name])) };

/** Restituisce null se l'oggetto è sbloccato, altrimenti la condizione mancante in italiano. */
export function lockedReason(save, item) {
  if (item.chestOnly) return save.profile.owned.includes(item.id) ? null : 'Solo nelle casse dei boss';
  const u = item.unlock;
  if (!u) return null;
  if (u.bosses && bossesDefeated(save) < u.bosses) return `Sconfiggi ${u.bosses} boss`;
  if (u.level && playerLevel(save.xp) < u.level) return `Raggiungi LV ${u.level}`;
  if (u.badge && !save.badges[u.badge]) return 'Ottieni il badge richiesto';
  if (u.reviews && (save.stats.reviewsDone || 0) < u.reviews) return `Completa ${u.reviews} ripassi`;
  if (u.stars3 && Object.values(save.levels).filter((l) => l.stars === 3).length < u.stars3) return `${u.stars3} livelli con 3 stelle`;
  return null;
}

export function buyItem(save, id) {
  const item = SHOP.find((i) => i.id === id);
  if (!item) return { ok: false, reason: 'Oggetto inesistente.' };
  if (save.profile.owned.includes(id)) return { ok: false, reason: 'Ce l\'hai già!' };
  const locked = lockedReason(save, item);
  if (locked) return { ok: false, reason: `Bloccato: ${locked}.` };
  if ((save.wallet || 0) < item.price) return { ok: false, reason: 'Punti insufficienti.' };
  save.wallet -= item.price;
  save.profile.owned.push(id);
  save.stats.purchases = (save.stats.purchases || 0) + 1;
  return { ok: true, item };
}

// ---------- Badge ----------
export const BADGES = [
  { id: 'primo-passo', name: 'Primo passo', desc: 'Completa il tuo primo livello.', icon: 'boot' },
  { id: 'cacciatore', name: 'Cacciatore di boss', desc: 'Sconfiggi il tuo primo boss.', icon: 'sword' },
  { id: 'tre-boss', name: 'Tre teste', desc: 'Sconfiggi 3 boss.', icon: 'skull' },
  { id: 'mondo', name: 'Esploratore', desc: 'Completa un mondo intero.', icon: 'flag' },
  { id: 'poliglotta', name: 'Poliglotta', desc: 'Completa livelli in 5 linguaggi diversi.', icon: 'globe' },
  { id: 'babele', name: 'Torre di Babele', desc: 'Completa almeno un livello in tutti i mondi.', icon: 'tower' },
  { id: 'serie-3', name: 'Fiammella', desc: 'Serie di 3 giorni.', icon: 'flame' },
  { id: 'serie-7', name: 'Falò', desc: 'Serie di 7 giorni.', icon: 'flame' },
  { id: 'serie-30', name: 'Vulcano', desc: 'Serie di 30 giorni.', icon: 'flame' },
  { id: 'senza-aiuti', name: 'Senza rotelle', desc: '10 livelli con 3 stelle.', icon: 'star' },
  { id: 'debugger', name: 'Acchiappabug', desc: 'Risolvi 5 esercizi "Trova il bug".', icon: 'bug' },
  { id: 'oracolo', name: 'Oracolo', desc: "Indovina 5 output.", icon: 'eye' },
  { id: 'ordinato', name: 'Ordinato', desc: 'Risolvi 5 esercizi "Riordina".', icon: 'stack' },
  { id: 'ripasso', name: 'Memoria d\'acciaio', desc: 'Completa 10 ripassi.', icon: 'brain' },
  { id: 'shopping', name: 'Fashion pixel', desc: 'Compra 3 oggetti.', icon: 'bag' },
  { id: 'xp-1000', name: 'Mille punti', desc: 'Raggiungi 1000 XP.', icon: 'gem' },
  { id: 'nottambulo', name: 'Nottambulo', desc: 'Completa un livello dopo mezzanotte.', icon: 'moon' },
];

/** Calcola i badge sbloccati. worlds: [{id, levels:[...], boss}] */
export function checkBadges(save, worlds = [], now = Date.now()) {
  const earned = [];
  const has = (id) => !!save.badges[id];
  const give = (id) => {
    if (!has(id)) {
      save.badges[id] = now;
      earned.push(BADGES.find((b) => b.id === id));
    }
  };
  const done = Object.entries(save.levels).filter(([, v]) => v.done);
  if (done.length >= 1) give('primo-passo');
  const bosses = done.filter(([, v]) => v.type === 'boss').length;
  if (bosses >= 1) give('cacciatore');
  if (bosses >= 3) give('tre-boss');
  const worldsTouched = new Set(done.map(([k]) => k.split('/')[0]));
  if (worldsTouched.size >= 5) give('poliglotta');
  if (worlds.length && worlds.every((w) => worldsTouched.has(w.id))) give('babele');
  for (const w of worlds) {
    const keys = w.levelKeys || [];
    if (keys.length && keys.every((k) => save.levels[k]?.done)) give('mondo');
  }
  const best = Math.max(save.streak.best, save.streak.current);
  if (best >= 3) give('serie-3');
  if (best >= 7) give('serie-7');
  if (best >= 30) give('serie-30');
  if (done.filter(([, v]) => v.stars === 3).length >= 10) give('senza-aiuti');
  const bt = save.stats.byType || {};
  if ((bt.bug || 0) >= 5) give('debugger');
  if ((bt.predict || 0) >= 5) give('oracolo');
  if ((bt.order || 0) >= 5) give('ordinato');
  if ((save.stats.reviewsDone || 0) >= 10) give('ripasso');
  if ((save.stats.purchases || 0) >= 3) give('shopping');
  if (save.xp >= 1000) give('xp-1000');
  const h = new Date(now).getHours();
  if (done.length && h >= 0 && h < 5 && done.some(([, v]) => now - v.lastAt < 5000)) give('nottambulo');
  return earned.filter(Boolean);
}
