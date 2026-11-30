// Regole di gioco pure (senza DOM): XP, cuori, monete, serie, ripasso, badge.
// Tutte le funzioni accettano `now` (ms) per essere testabili.

export const MAX_HEARTS = 5;
export const HEART_REGEN_MS = 20 * 60 * 1000;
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
    version: 1,
    createdAt: now,
    profile: {
      name: 'Pixel',
      avatar: { skin: 1, hair: 0, hairColor: 0, shirt: 0, hat: 'nessuno', acc: 'nessuno' },
      owned: ['nessuno'],
    },
    xp: 0,
    coins: 20,
    hearts: { count: MAX_HEARTS, updatedAt: now },
    streak: { current: 0, best: 0, lastDay: null },
    levels: {},
    drafts: {},
    review: {},
    badges: {},
    stats: { checks: 0, passes: 0, fails: 0, reviewsDone: 0, byType: {}, purchases: 0 },
    settings: { sound: true, music: false, animations: true, fontSize: 15, runnerUrl: '', runnerToken: '' },
  };
}

/** Unisce un salvataggio (es. importato) con i valori predefiniti, per compatibilità futura. */
export function migrateSave(raw, now = Date.now()) {
  const base = newSave(now);
  if (!raw || typeof raw !== 'object') return base;
  const out = { ...base, ...raw };
  out.profile = { ...base.profile, ...(raw.profile || {}) };
  out.profile.avatar = { ...base.profile.avatar, ...((raw.profile || {}).avatar || {}) };
  if (!Array.isArray(out.profile.owned)) out.profile.owned = ['nessuno'];
  out.hearts = { ...base.hearts, ...(raw.hearts || {}) };
  out.streak = { ...base.streak, ...(raw.streak || {}) };
  out.stats = { ...base.stats, ...(raw.stats || {}) };
  out.stats.byType = { ...(raw.stats?.byType || {}) };
  out.settings = { ...base.settings, ...(raw.settings || {}) };
  for (const k of ['levels', 'drafts', 'review', 'badges']) out[k] = { ...(raw[k] || {}) };
  out.version = 1;
  return out;
}

export function validateImport(obj) {
  if (!obj || typeof obj !== 'object') return 'Il file non contiene un salvataggio valido.';
  if (obj.app !== 'pixelcode') return 'Questo file non sembra un salvataggio di PixelCode.';
  if (!obj.save || typeof obj.save !== 'object') return 'Salvataggio mancante nel file.';
  if (typeof obj.save.xp !== 'number' || typeof obj.save.levels !== 'object') return 'Salvataggio danneggiato.';
  return null;
}

// ---------- Livello giocatore ----------
export function playerLevel(xp) {
  return Math.floor(Math.sqrt(Math.max(0, xp) / 40)) + 1;
}
export function xpForLevel(level) {
  return (level - 1) * (level - 1) * 40;
}

// ---------- Cuori ----------
export function refreshHearts(save, now = Date.now()) {
  const h = save.hearts;
  if (h.count >= MAX_HEARTS) {
    h.updatedAt = now;
    return save;
  }
  const gained = Math.floor((now - h.updatedAt) / HEART_REGEN_MS);
  if (gained > 0) {
    h.count = Math.min(MAX_HEARTS, h.count + gained);
    h.updatedAt = h.count >= MAX_HEARTS ? now : h.updatedAt + gained * HEART_REGEN_MS;
  }
  return save;
}

export function msToNextHeart(save, now = Date.now()) {
  if (save.hearts.count >= MAX_HEARTS) return 0;
  return Math.max(0, HEART_REGEN_MS - (now - save.hearts.updatedAt));
}

export function loseHeart(save, now = Date.now()) {
  refreshHearts(save, now);
  if (save.hearts.count >= MAX_HEARTS) save.hearts.updatedAt = now;
  save.hearts.count = Math.max(0, save.hearts.count - 1);
  return save.hearts.count;
}

export function gainHeart(save, n = 1, now = Date.now()) {
  refreshHearts(save, now);
  save.hearts.count = Math.min(MAX_HEARTS, save.hearts.count + n);
  if (save.hearts.count >= MAX_HEARTS) save.hearts.updatedAt = now;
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
 * ctx: { key, type, baseXp, attempts, hintsUsed, solutionSeen, isReview }
 */
export function completeLevel(save, ctx, now = Date.now()) {
  const prev = save.levels[ctx.key];
  const stars = starsFor(ctx);
  const first = !prev || !prev.done;
  let xp = 0;
  let coins = 0;
  if (first) {
    xp = ctx.solutionSeen ? Math.round(ctx.baseXp / 2) : ctx.baseXp + (stars === 3 ? 10 : 0);
    coins = ctx.solutionSeen ? 0 : ctx.type === 'boss' ? 50 : 5 + stars * 3;
  } else if (stars > (prev.stars || 0)) {
    xp = 5 * (stars - (prev.stars || 0));
    coins = 2;
  } else {
    xp = 2;
  }
  if (ctx.isReview) {
    xp += 5;
    coins += 2;
  }
  const streak = touchStreak(save, now);
  if (streak.extended && streak.current > 1) coins += Math.min(20, streak.current * 2);
  save.xp += xp;
  save.coins += coins;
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
  return { xp, coins, stars, first, streak };
}

// ---------- Negozio ----------
export const SHOP = [
  { id: 'berretto', slot: 'hat', name: 'Berretto', price: 30 },
  { id: 'fascia', slot: 'hat', name: 'Fascia da ninja', price: 40 },
  { id: 'cuffie', slot: 'hat', name: 'Cuffie chiptune', price: 60 },
  { id: 'cilindro', slot: 'hat', name: 'Cilindro', price: 80 },
  { id: 'mago', slot: 'hat', name: 'Cappello da mago', price: 120 },
  { id: 'corona', slot: 'hat', name: 'Corona pixel', price: 250 },
  { id: 'occhiali', slot: 'acc', name: 'Occhiali', price: 35 },
  { id: 'occhiali-sole', slot: 'acc', name: 'Occhiali da sole', price: 70 },
  { id: 'sciarpa', slot: 'acc', name: 'Sciarpa', price: 50 },
  { id: 'mantello', slot: 'acc', name: 'Mantello', price: 150 },
];

export function buyItem(save, id) {
  const item = SHOP.find((i) => i.id === id);
  if (!item) return { ok: false, reason: 'Oggetto inesistente.' };
  if (save.profile.owned.includes(id)) return { ok: false, reason: 'Ce l\'hai già!' };
  if (save.coins < item.price) return { ok: false, reason: 'Monete insufficienti.' };
  save.coins -= item.price;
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
