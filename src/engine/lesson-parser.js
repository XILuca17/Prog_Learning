// Parser del formato lezione (Markdown con front-matter).
// Il formato è documentato in docs/FORMATO-LEZIONI.md.

const SECTION_ALIASES = {
  spiegazione: 'explanation',
  esempio: 'example',
  esercizio: 'task',
  codice: 'code',
  test: 'tests',
  'output atteso': 'expectedOutput',
  dati: 'setup',
  suggerimenti: 'hints',
  soluzione: 'solution',
};

export const EXERCISE_TYPES = ['code', 'fill', 'bug', 'order', 'predict', 'boss'];

export const TYPE_LABELS = {
  code: 'Scrivi il codice',
  fill: 'Completa gli spazi',
  bug: 'Trova il bug',
  order: 'Riordina le righe',
  predict: "Prevedi l'output",
  boss: 'Boss finale',
};

function parseFrontMatter(src) {
  const meta = {};
  if (!src.startsWith('---')) return { meta, body: src };
  const end = src.indexOf('\n---', 3);
  if (end === -1) return { meta, body: src };
  const block = src.slice(3, end).trim();
  for (const line of block.split('\n')) {
    const m = line.match(/^([A-Za-z_][\w-]*)\s*:\s*(.*)$/);
    if (!m) continue;
    let v = m[2].trim();
    if (/^-?\d+(\.\d+)?$/.test(v)) v = Number(v);
    else if (v === 'true' || v === 'false') v = v === 'true';
    else if (/^".*"$/.test(v) || /^'.*'$/.test(v)) v = v.slice(1, -1);
    meta[m[1]] = v;
  }
  return { meta, body: src.slice(end + 4).replace(/^\r?\n/, '') };
}

/** Divide il corpo in sezioni "# Titolo", ignorando i titoli dentro i blocchi di codice. */
function splitSections(body) {
  const sections = {};
  let current = null;
  let fence = null;
  for (const line of body.split('\n')) {
    const f = line.match(/^(\s*)(`{3,}|~{3,})/);
    if (f) {
      if (!fence) fence = f[2];
      else if (line.trim().startsWith(fence) && line.trim().replace(/[`~]/g, '') === '') fence = null;
    }
    const h = !fence && !f && line.match(/^#\s+(.+?)\s*$/);
    if (h) {
      const low = h[1].toLowerCase();
      const ph = low.match(/^(fase|test|suggerimenti) (\d)$/);
      const key = ph ? `${ph[1]}:${ph[2]}` : SECTION_ALIASES[low];
      current = key || `extra:${h[1]}`;
      sections[current] = [];
      continue;
    }
    if (current) sections[current].push(line);
  }
  const out = {};
  for (const [k, lines] of Object.entries(sections)) out[k] = lines.join('\n').trim();
  return out;
}

/** Estrae il primo blocco di codice recintato. Se non c'è, restituisce null. */
export function firstCodeBlock(text) {
  if (!text) return null;
  const lines = text.split('\n');
  let start = -1;
  let fence = '';
  let lang = '';
  for (let i = 0; i < lines.length; i++) {
    const m = lines[i].match(/^\s*(`{3,}|~{3,})\s*([\w+#-]*)\s*$/);
    if (start === -1 && m) {
      start = i + 1;
      fence = m[1];
      lang = m[2];
    } else if (start !== -1 && lines[i].trim() === fence) {
      return { lang, code: lines.slice(start, i).join('\n') };
    }
  }
  return null;
}

function parseHints(text) {
  if (!text) return [];
  const hints = [];
  let cur = null;
  let fence = false;
  for (const line of text.split('\n')) {
    if (/^\s*(`{3,}|~{3,})/.test(line)) fence = !fence;
    const m = !fence && line.match(/^\s*(?:\d+[.)]|[-*])\s+(.*)$/);
    if (m) {
      if (cur !== null) hints.push(cur.trim());
      cur = m[1];
    } else if (cur !== null) {
      cur += '\n' + line;
    }
  }
  if (cur !== null) hints.push(cur.trim());
  return hints;
}

export function parseLesson(src, { id = '', world = '' } = {}) {
  const { meta, body } = parseFrontMatter(src.replace(/\r\n/g, '\n'));
  const s = splitSections(body);
  const code = firstCodeBlock(s.code);
  const solution = firstCodeBlock(s.solution);
  const tests = firstCodeBlock(s.tests);
  const expected = firstCodeBlock(s.expectedOutput);
  const setup = firstCodeBlock(s.setup);
  const example = firstCodeBlock(s.example);
  const type = meta.type || 'code';
  const lesson = {
    id: meta.id || id,
    world,
    title: meta.title || 'Senza titolo',
    type,
    topic: meta.topic || '',
    xp: Number(meta.xp) || (type === 'boss' ? 100 : 20),
    timeout: Number(meta.timeout) || 0,
    mode: meta.mode || '',
    meta,
    explanation: s.explanation || '',
    exampleText: s.example || '',
    example: example ? example.code : '',
    task: s.task || '',
    code: code ? code.code : '',
    tests: tests ? tests.code : '',
    expectedOutput: expected ? expected.code : null,
    setup: setup ? setup.code : '',
    hints: parseHints(s.hints),
    solution: solution ? solution.code : '',
  };
  // Boss a fasi: "# Fase 1" (obiettivo), "# Test 1", facoltativo "# Suggerimenti 1"
  lesson.phases = [];
  for (let k = 1; k <= 5; k++) {
    if (!s[`fase:${k}`] && !s[`test:${k}`]) break;
    const t = firstCodeBlock(s[`test:${k}`]);
    lesson.phases.push({ task: s[`fase:${k}`] || '', tests: t ? t.code : '', hints: parseHints(s[`suggerimenti:${k}`]) });
  }
  if (lesson.phases.length && !lesson.tests) lesson.tests = lesson.phases.map((p) => p.tests).join('\n');
  if (!EXERCISE_TYPES.includes(type)) lesson.errors = [`tipo sconosciuto: ${type}`];
  return lesson;
}

/** Problemi strutturali di una lezione (usato dalla validazione e dai test). */
export function lintLesson(l) {
  const problems = [];
  if (!l.title) problems.push('manca il titolo');
  if (!l.explanation) problems.push('manca la sezione Spiegazione');
  if (!l.task) problems.push('manca la sezione Esercizio');
  if (!l.code && l.type !== 'code' && l.type !== 'boss') problems.push('manca il blocco Codice');
  if (l.type === 'predict') {
    if (!l.code) problems.push("predict: manca il programma da leggere");
  } else {
    if (!l.solution) problems.push('manca la Soluzione');
    if (!l.tests && l.expectedOutput == null) problems.push('servono Test o Output atteso');
    if (l.type === 'boss' && l.phases.length && l.phases.length !== 3) problems.push('il boss deve avere 3 fasi');
    for (const [i, p] of l.phases.entries()) {
      if (!p.task) problems.push(`fase ${i + 1}: manca l'obiettivo`);
      if (!p.tests) problems.push(`fase ${i + 1}: mancano i test`);
    }
  }
  if (l.type === 'fill' && !/_{3,}/.test(l.code)) problems.push('fill: nessuno spazio ___ nel codice');
  if (l.type === 'order' && l.code.split('\n').filter((x) => x.trim()).length < 3)
    problems.push('order: servono almeno 3 righe');
  if (l.hints.length < 2) problems.push('servono almeno 2 suggerimenti');
  if (l.errors) problems.push(...l.errors);
  return problems;
}

/** Spazi da completare: sequenze di 3+ underscore. */
export const BLANK_RE = /_{3,}/g;

export function fillBlanks(template, answers) {
  let i = 0;
  return template.replace(BLANK_RE, () => answers[i++] ?? '');
}

export function countBlanks(template) {
  return (template.match(BLANK_RE) || []).length;
}

/** Mescola le righe in modo deterministico (seed) e mai nell'ordine originale. */
export function shuffleLines(lines, seed = 1) {
  const idx = lines.map((_, i) => i);
  let s = seed >>> 0 || 1;
  const rnd = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  for (let tries = 0; tries < 10; tries++) {
    for (let i = idx.length - 1; i > 0; i--) {
      const j = Math.floor(rnd() * (i + 1));
      [idx[i], idx[j]] = [idx[j], idx[i]];
    }
    if (idx.some((v, i) => v !== i)) break;
  }
  if (idx.every((v, i) => v === i) && idx.length > 1) idx.reverse();
  return idx;
}

export function normalizeOutput(s) {
  return String(s ?? '')
    .replace(/\r\n/g, '\n')
    .split('\n')
    .map((l) => l.replace(/\s+$/, ''))
    .join('\n')
    .replace(/^\n+|\n+$/g, '');
}
