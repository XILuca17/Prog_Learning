// Barra dei simboli per il telefono: per ogni linguaggio i simboli più usati.
// Le coppie (parentesi, virgolette) si inseriscono già chiuse con il cursore in mezzo.
const PAIRS = { '()': ['(', ')'], '[]': ['[', ']'], '{}': ['{', '}'], '""': ['"', '"'], "''": ["'", "'"], '<>': ['<', '>'], '``': ['`', '`'] };
const COMMON_ACTIONS = [
  { k: 'tab', label: '⇥', aria: 'Tabulazione' },
  { k: 'undo', label: '↶', aria: 'Annulla' },
  { k: 'redo', label: '↷', aria: 'Ripeti' },
  { k: 'left', label: '◀', aria: 'Cursore a sinistra' },
  { k: 'right', label: '▶', aria: 'Cursore a destra' },
];
const BY_LANG = {
  python: ['()', ':', '[]', '""', '=', '{}', "''", '_', '.', ',', '#', '+', '-', '*', '/', '%', '<', '>', '!', 'f""'],
  javascript: ['()', '{}', ';', '[]', '=>', '""', '``', '=', '.', ',', '===', '!', '&&', '||', '<', '>', '+', '-', '*', '/', '${}'],
  typescript: ['()', '{}', ';', ':', '[]', '=>', '""', '``', '<>', '=', '.', ',', '|', '!', '&&', '?', '+', '-'],
  sql: ['()', '*', ',', ';', "''", '=', '<', '>', '.', '_', '%', 'SELECT', 'FROM', 'WHERE', 'ORDER BY', 'GROUP BY'],
  htmlcss: ['<>', '</', '/>', '=', '""', '{}', ':', ';', '#', '.', '-', '()', '%'],
  c: ['()', '{}', ';', '[]', '""', "''", '*', '&', '=', '==', '<', '>', '->', '#', '%d', '\\n', '+', '-', '/'],
  cpp: ['()', '{}', ';', '<>', '[]', '""', '::', '<<', '&', '*', '=', '->', '.', '+', '-', '/'],
  csharp: ['()', '{}', ';', '[]', '""', '=>', '<>', '.', '=', '!', '&&', '||', '$""', '+', '-'],
  java: ['()', '{}', ';', '[]', '""', '<>', '.', '=', '==', '!', '&&', '||', '->', '+', '-', '@'],
  kotlin: ['()', '{}', '""', ':', '<>', '->', '.', '=', '?', '!!', '?.', '$', '[]', '+', '-'],
  swift: ['()', '{}', '""', ':', '[]', '->', '.', '=', '?', '!', '\\()', '<>', '+', '-'],
  rust: ['()', '{}', ';', '::', '&', '<>', '""', '!', '->', '=>', '.', '=', '|', '?', '[]', "'"],
  go: ['()', '{}', ':=', '[]', '""', '.', '=', '*', '&', ',', '<-', '!', '+', '-'],
  php: ['$', '()', '{}', ';', '->', '[]', '""', "''", '=>', '.', '=', '<?php', '!', '+'],
  ruby: ['()', '[]', '{}', '""', '|', ':', '.', '=', '#{}', '=>', '@', '!', '?', '+'],
  bash: ['$', '""', '[]', '()', '|', ';', '>', '&&', '=', '-', '/', '{}', "''", '#'],
};

export function keysFor(lang) {
  const keys = BY_LANG[lang] || BY_LANG.javascript;
  return [...COMMON_ACTIONS, ...keys.map((k) => ({ k, label: k, aria: `Inserisci ${k}` }))];
}

/** Esegue un tasto della barra sul widget (editor completo o campo di testo). */
export function applyKey(widget, key, indent) {
  if (key === 'tab') return widget.command ? widget.command('indent') : widget.insert(indent);
  if (['undo', 'redo', 'left', 'right'].includes(key)) return widget.command?.(key);
  if (PAIRS[key] && widget.insertPair) return widget.insertPair(...PAIRS[key]);
  if (key === 'f""' && widget.insertPair) return widget.insertPair('f"', '"');
  if (key === '${}' && widget.insertPair) return widget.insertPair('${', '}');
  if (key === '#{}' && widget.insertPair) return widget.insertPair('#{', '}');
  if (key === '$""' && widget.insertPair) return widget.insertPair('$"', '"');
  if (key === '\\()' && widget.insertPair) return widget.insertPair('\\(', ')');
  return widget.insert(key);
}
