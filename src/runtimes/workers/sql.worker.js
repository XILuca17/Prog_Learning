// SQL reale: SQLite compilato in WebAssembly (sql.js). Un database nuovo a ogni esecuzione.
import initSqlJs from 'sql.js/dist/sql-wasm-browser.js';
import { lockDownWorkerGlobals } from '../lockdown.js';

let SQL = null;

function table(res) {
  if (!res) return '';
  const { columns, values } = res;
  const cells = [columns, ...values.map((r) => r.map((v) => (v === null ? 'NULL' : String(v))))];
  const w = columns.map((_, i) => Math.max(...cells.map((r) => r[i].length)));
  const line = (r) => '| ' + r.map((c, i) => c.padEnd(w[i])).join(' | ') + ' |';
  const sep = '+-' + w.map((n) => '-'.repeat(n)).join('-+-') + '-+';
  return [sep, line(columns), sep, ...values.map((r) => line(r.map((v) => (v === null ? 'NULL' : String(v))))), sep, `(${values.length} ${values.length === 1 ? 'riga' : 'righe'})`].join('\n');
}

function lineOf(sql, offset) {
  return sql.slice(0, offset).split('\n').length;
}

function run({ code, tests, setup, mode }) {
  const db = new SQL.Database();
  const out = [];
  try {
    if (setup) db.exec(setup);
  } catch (e) {
    return { stdout: '', error: { message: 'Errore nei dati della lezione: ' + e.message } };
  }
  // Esegue le istruzioni dell'utente una alla volta, ricordando l'ultima SELECT.
  let lastSelect = null;
  let lastResult = null;
  let changes = 0;
  let offset = 0;
  try {
    for (const stmt of db.iterateStatements(code)) {
      const text = stmt.getSQL();
      const cols = stmt.getColumnNames();
      if (cols.length) {
        const values = [];
        while (stmt.step()) values.push(stmt.get());
        lastSelect = text;
        lastResult = { columns: cols, values };
      } else {
        stmt.step();
        changes += db.getRowsModified();
      }
      stmt.free();
      offset = code.indexOf(text, offset) + text.length;
    }
  } catch (e) {
    const line = lineOf(code, offset) + (code.slice(offset).match(/^\s*\n/) ? 1 : 0);
    const msg = String(e.message || e);
    db.close();
    return { stdout: out.join('\n'), compileError: { type: 'SQLError', message: msg, line, text: `Errore SQL: ${msg}` } };
  }
  if (lastResult) out.push(table(lastResult));
  else out.push(changes ? `OK: ${changes} ${changes === 1 ? 'riga modificata' : 'righe modificate'}` : 'OK');
  if (mode === 'test' && tests) {
    if (lastSelect) {
      try {
        db.exec(`CREATE TEMP TABLE risultato AS ${lastSelect.replace(/;\s*$/, '')}`);
      } catch {
        /* la query non si presta a diventare tabella */
      }
    }
    // Ogni test: una riga di commento "-- nome" seguita da una query che restituisce 1 (vero) o 0.
    const blocks = [];
    let cur = null;
    for (const line of tests.split('\n')) {
      const m = line.match(/^\s*--\s*(.+)$/);
      if (m) {
        cur = { name: m[1].trim(), sql: '' };
        blocks.push(cur);
      } else if (cur && line.trim()) cur.sql += line + '\n';
    }
    for (const b of blocks) {
      try {
        const r = db.exec(b.sql);
        const v = r.length ? r[r.length - 1].values[0]?.[0] : null;
        const ok = v === 1 || v === '1';
        out.push(`##TEST|${ok ? 'OK' : 'FAIL'}|${b.name}|${ok ? '' : 'la verifica non è soddisfatta'}`);
      } catch (e) {
        out.push(`##TEST|FAIL|${b.name}|${String(e.message).replace(/\|/g, '/')}`);
      }
    }
  }
  db.close();
  return { stdout: out.join('\n') };
}

self.onmessage = async (e) => {
  const m = e.data;
  if (m.type === 'init') {
    try {
      SQL = await initSqlJs({ locateFile: () => m.base + 'runtimes/sqljs/sql-wasm-browser.wasm' });
      lockDownWorkerGlobals();
      self.postMessage({ type: 'ready', info: {} });
    } catch (err) {
      self.postMessage({ type: 'init-error', message: String(err.message || err) });
    }
  } else if (m.type === 'run') {
    let result;
    try {
      result = run(m.payload);
    } catch (err) {
      result = { stdout: '', error: { message: String(err.message || err) } };
    }
    self.postMessage({ type: 'result', id: m.id, result });
  }
};
