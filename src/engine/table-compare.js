// Confronto "elastico" di tabelle per gli esercizi SQL "prevedi il risultato".
// Il giocatore compila una griglia (intestazioni + righe); il motore legge la tabella reale
// stampata da SQLite e le confronta ignorando bordi, spazi, maiuscole e formato dei numeri.

/** Legge le tabelle ASCII stampate dal runtime SQL (+----+ | a | b | ...). */
export function parseAsciiTables(text) {
  const tables = [];
  const lines = String(text || '').split('\n');
  let i = 0;
  while (i < lines.length) {
    if (/^\+-[-+]*\+\s*$/.test(lines[i]) && /^\|.*\|\s*$/.test(lines[i + 1] || '')) {
      const cells = (l) => l.trim().slice(1, -1).split('|').map((c) => c.trim());
      const columns = cells(lines[i + 1]);
      const rows = [];
      i += 3; // bordo, intestazione, bordo
      while (i < lines.length && /^\|.*\|\s*$/.test(lines[i])) rows.push(cells(lines[i++]));
      i++; // bordo finale
      tables.push({ columns, rows });
    } else i++;
  }
  return tables;
}

/** Normalizza una cella: spazi, maiuscole, NULL/vuoto, numeri (500 = 500.0 = 500,0). */
export function normCell(v) {
  let s = String(v ?? '').trim().replace(/\s+/g, ' ');
  if (/^(null|\(null\)|nil|none|-)$/i.test(s)) return '';
  s = s.replace(/^'(.*)'$|^"(.*)"$/, (_, a, b) => a ?? b);
  const num = s.replace(',', '.');
  if (/^[+-]?\d+(\.\d+)?$/.test(num)) return String(Number(num));
  return s.toLowerCase();
}

/** Toglie righe e colonne completamente vuote dalla griglia del giocatore. */
export function cleanGrid({ columns = [], rows = [] }) {
  const ncol = Math.max(columns.length, ...rows.map((r) => r.length), 0);
  const keepCol = [];
  for (let c = 0; c < ncol; c++) {
    if (String(columns[c] ?? '').trim() || rows.some((r) => String(r[c] ?? '').trim())) keepCol.push(c);
  }
  return {
    columns: keepCol.map((c) => columns[c] ?? ''),
    rows: rows.filter((r) => keepCol.some((c) => String(r[c] ?? '').trim())).map((r) => keepCol.map((c) => r[c] ?? '')),
  };
}

/** La query finale ha un ORDER BY (fuori dalle parentesi)? Se no, l'ordine delle righe non conta. */
export function queryIsOrdered(sql) {
  const statements = String(sql || '').split(';').map((s) => s.trim()).filter(Boolean);
  const selects = statements.filter((s) => /^(select|with)\b/i.test(s));
  let last = selects[selects.length - 1] || '';
  let prev;
  do {
    prev = last;
    last = last.replace(/\([^()]*\)/g, ' ');
  } while (last !== prev);
  return /\border\s+by\b/i.test(last);
}

/**
 * Confronta la griglia del giocatore con la tabella reale.
 * Restituisce { ok, reason, diff: { row, col } | null } — reason non rivela i valori giusti.
 */
export function compareTables(userGrid, actual, { ordered = true } = {}) {
  const u = cleanGrid(userGrid);
  if (!actual) return { ok: false, reason: 'La query non produce una tabella.', diff: null };
  if (!u.columns.length && !u.rows.length) return { ok: false, reason: 'La tabella è vuota: scrivi le intestazioni e le righe.', diff: null };
  if (u.columns.length !== actual.columns.length)
    return { ok: false, reason: `Il numero di colonne non è giusto (ne hai ${u.columns.length}).`, diff: null };
  for (let c = 0; c < actual.columns.length; c++) {
    if (normCell(u.columns[c]) !== normCell(actual.columns[c]))
      return { ok: false, reason: `Il nome della colonna ${c + 1} non è giusto. Ricorda: con AS la colonna prende il nome dell'alias.`, diff: { row: 0, col: c + 1 } };
  }
  if (u.rows.length !== actual.rows.length)
    return { ok: false, reason: `Il numero di righe non è giusto (ne hai ${u.rows.length}).`, diff: null };
  const key = (r) => r.map(normCell).join('\u0001');
  const firstDiff = () => {
    for (let r = 0; r < actual.rows.length; r++)
      for (let c = 0; c < actual.columns.length; c++)
        if (normCell(u.rows[r][c]) !== normCell(actual.rows[r][c])) return { row: r + 1, col: c + 1 };
    return null;
  };
  const d = firstDiff();
  if (!d) return { ok: true, reason: '', diff: null };
  if (!ordered) {
    const a = actual.rows.map(key).sort();
    const b = u.rows.map(key).sort();
    if (a.every((x, i) => x === b[i])) return { ok: true, reason: '', diff: null };
  } else {
    const a = actual.rows.map(key).sort();
    const b = u.rows.map(key).sort();
    if (a.every((x, i) => x === b[i])) return { ok: false, reason: 'Le righe sono giuste ma nell\'ordine sbagliato: guarda l\'ORDER BY.', diff: d };
  }
  return { ok: false, reason: 'Alcuni valori non sono giusti.', diff: d };
}

/** Testo semplice della griglia (per il salvataggio e per gli aiuti). */
export function gridToText({ columns = [], rows = [] }) {
  return [columns, ...rows].map((r) => r.join(' | ')).join('\n');
}
