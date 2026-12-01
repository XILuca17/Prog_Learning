// Configurazione di gioco in UN SOLO posto: PV, danni, rarità, probabilità delle casse,
// pet con le loro abilità e boost di esperienza. Cambia i numeri qui per bilanciare il gioco.

// ---------- Punti vita ----------
export const PV = {
  max: 100, // PV del personaggio
  errorDamage: 25, // PV persi per ogni consegna sbagliata ("Attacca" / "Verifica")
  bossMax: 300, // PV del boss: ogni fase superata gliene toglie bossMax / numero di fasi
};

// ---------- Rarità (stessi colori per casse, cosmetici e pet) ----------
export const RARITIES = [
  { id: 'comune', name: 'Comune', color: '#4cc94c' },
  { id: 'raro', name: 'Raro', color: '#a45dff' },
  { id: 'epico', name: 'Epico', color: '#e8455a' },
  { id: 'leggendario', name: 'Leggendario', color: '#ffd35c' },
];
export const RARITY = Object.fromEntries(RARITIES.map((r) => [r.id, r]));

// ---------- Casse ----------
// Probabilità in percentuale (Comune / Raro / Epico / Leggendario) per difficoltà del boss.
// La difficoltà dipende dalla posizione della sezione nel mondo: primo terzo facile, poi medio, ultimo terzo difficile.
export const DROP_TABLES = {
  facile: { comune: 70, raro: 25, epico: 4.5, leggendario: 0.5 },
  medio: { comune: 45, raro: 40, epico: 13, leggendario: 2 },
  difficile: { comune: 20, raro: 45, epico: 28, leggendario: 7 },
};
export const DIFFICULTIES = ['facile', 'medio', 'difficile'];
export const DIFFICULTY_NAMES = { facile: 'Facile', medio: 'Medio', difficile: 'Difficile' };

export const CHESTS = {
  pityAfter: 5, // dopo 5 casse (dello stesso tipo) senza Epico/Leggendario, la successiva è almeno Epica
  fragmentsPerDuplicate: { comune: 5, raro: 10, epico: 25, leggendario: 50 }, // pet doppione → frammenti
  // Cassa dei cosmetici: probabilità che contenga un boost di XP invece di un cosmetico
  boostChance: 0.3,
  // Se hai già tutti i cosmetici di quella rarità ricevi punti
  duplicatePoints: { comune: 200, raro: 500, epico: 1200, leggendario: 3000 },
};

// ---------- Boost di esperienza (dalla cassa dei cosmetici) ----------
export const BOOSTS = {
  comune: { mult: 1.5, minutes: 30, name: 'XP ×1,5 per 30 minuti' },
  raro: { mult: 2, minutes: 30, name: 'Doppi XP per 30 minuti' },
  epico: { mult: 2, minutes: 60, name: 'Doppi XP per 1 ora' },
  leggendario: { mult: 3, minutes: 60, name: 'Tripli XP per 1 ora' },
};

// ---------- Pet ----------
// uses: quante volte si può usare l'abilità ('level' = per livello, 'fight' = per boss fight).
// Gli aiuti dei pet NON riducono le stelle e non mostrano mai la soluzione.
export const PETS = [
  { id: 'bug', name: 'Bug', rarity: 'comune', kind: 'help', uses: { per: 'level', n: 1 },
    desc: 'Segnala la riga del primo errore (1 volta per livello).' },
  { id: 'scoiattolo', name: 'Scoiattolo', rarity: 'comune', kind: 'passive', pointsBonus: 0.1,
    desc: '+10% punti guadagnati.' },
  { id: 'tartaruga', name: 'Tartaruga', rarity: 'comune', kind: 'help', uses: { per: 'level', n: 1 },
    desc: 'Spiega con calma, in parole semplici, il messaggio di errore (1 volta per livello).' },
  { id: 'gufo', name: 'Gufo', rarity: 'raro', kind: 'help', uses: { per: 'level', n: 1 },
    desc: 'Ti ricorda il concetto da usare (1 volta per livello).' },
  { id: 'polpo', name: 'Polpo', rarity: 'raro', kind: 'passive', xpBonus: 0.2,
    desc: '+20% XP.' },
  { id: 'volpe', name: 'Volpe', rarity: 'raro', kind: 'help', uses: { per: 'level', n: 1 },
    desc: 'Mostra la sintassi di un comando con un esempio diverso dall\'esercizio (1 volta per livello).' },
  { id: 'golem', name: 'Golem', rarity: 'epico', kind: 'passive', shield: 1,
    desc: 'Annulla il primo danno subito in ogni boss fight.' },
  { id: 'gatto', name: 'Gatto del debug', rarity: 'epico', kind: 'help', uses: { per: 'level', n: 1 },
    desc: 'Spiega perché il codice non funziona, senza darti la soluzione (1 volta per livello).' },
  { id: 'draghetto', name: 'Draghetto', rarity: 'epico', kind: 'passive', streak: 3, heal: 25,
    desc: '3 consegne di fila corrette al primo tentativo ridanno 25 PV (max 100).' },
  { id: 'fenice', name: 'Fenice', rarity: 'leggendario', kind: 'passive', revive: 25,
    desc: 'A 0 PV ti rianima con 25 PV (1 volta per boss fight).' },
  { id: 'unicorno', name: 'Unicorno', rarity: 'leggendario', kind: 'help', uses: { per: 'fight', n: 1 },
    desc: 'Su un test fallito confronta il risultato atteso e quello ottenuto e indica dove divergono (1 volta per livello o boss fight).' },
];
export const PET = Object.fromEntries(PETS.map((p) => [p.id, p]));
