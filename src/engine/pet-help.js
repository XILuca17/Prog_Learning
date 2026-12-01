// Aiuti dei pet: tutti calcolati con regole fisse (niente IA, niente contenuti per livello).
// Regola d'oro: non mostrano MAI la soluzione, solo indizi su dove e perché il codice sbaglia.
// Ogni funzione restituisce { ok, html } — ok=false significa "questo aiuto qui non serve" (l'uso non viene consumato).
import { describeFailure } from './errors.js';
import { pickSyntaxCard } from './syntax-cards.js';

const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

function firstError(verdict) {
  return verdict?.compileError || verdict?.error || null;
}

// ---------- Bug: la riga del primo errore ----------
export function bugHelp(verdict) {
  const err = firstError(verdict);
  if (err && err.line && !err.inTests) return { ok: true, line: err.line, html: `Bzz! Il primo errore è alla <b>riga ${err.line}</b>. L'ho evidenziata nell'editor.` };
  if (err) return { ok: false, html: 'Bzz… l\'errore non ha un numero di riga preciso (succede dentro i test). Controlla i nomi delle funzioni che i test usano.' };
  return { ok: false, html: 'Bzz… nessun errore di scrittura: il codice gira, ma il risultato non è quello giusto. Il problema è nella logica.' };
}

// ---------- Tartaruga: spiegazione lenta e passo passo ----------
const CHECKLISTS = [
  [/syntax|sintassi|SyntaxError|expected|unexpected|parse|unterminated|never closed|EOF/i, 'errore di scrittura (sintassi)', [
    'Conta le parentesi ( ) [ ] { }: ognuna aperta deve essere chiusa.',
    'Controlla le virgolette delle stringhe: aperte e chiuse con lo stesso simbolo.',
    'Guarda la riga indicata E quella prima: spesso l\'errore vero è una riga sopra.',
    'Controlla i separatori del linguaggio: due punti, punto e virgola, virgole.',
  ]],
  [/not defined|undefined|cannot find|not found|undeclared|unresolved|NameError|does not exist|no such/i, 'nome sconosciuto', [
    'Il computer non conosce un nome: è scritto uguale ovunque? Maiuscole e minuscole contano.',
    'La variabile o funzione è stata creata PRIMA di essere usata?',
    'Il nome della funzione è esattamente quello richiesto dall\'esercizio?',
  ]],
  [/type|TypeError|mismatch|cannot convert|incompatible|cannot be applied/i, 'tipi che non vanno d\'accordo', [
    'Stai mescolando testo e numeri? "5" (testo) è diverso da 5 (numero).',
    'Controlla cosa restituisce ogni funzione che usi.',
    'Se serve, converti esplicitamente il valore (da testo a numero o viceversa).',
  ]],
  [/index|bounds|range|IndexError|KeyError|key/i, 'posizione o chiave che non esiste', [
    'Gli indici partono da 0: l\'ultimo elemento è alla posizione lunghezza − 1.',
    'Il ciclo va un passo troppo in là? Controlla < e <=.',
    'Prima di leggere una chiave in un dizionario/mappa, verifica che ci sia.',
  ]],
  [/null|nil|None|undefined/i, 'valore vuoto', [
    'Una variabile è vuota (null/None/nil): da dove dovrebbe prendere il valore?',
    'Una funzione che dovrebbe restituire qualcosa forse non ha il return.',
  ]],
];

export function tartarugaHelp(language, verdict) {
  if (verdict.timedOut) return { ok: true, html: 'Calma, piano piano… Il programma non finiva più: quasi sempre è un <b>ciclo infinito</b>.<ul><li>La condizione del ciclo diventa prima o poi falsa?</li><li>La variabile che controlli cambia a ogni giro?</li><li>Una ricorsione ha il suo caso base?</li></ul>' };
  const err = firstError(verdict);
  if (!err) return { ok: false, html: 'Nessun messaggio di errore da spiegare: il programma gira ma i test non sono contenti. Il Gatto del debug o l\'Unicorno sono più adatti qui!' };
  const info = describeFailure(language, verdict);
  const text = `${err.text || err.message || ''}\n${verdict.stderr || ''}`;
  const found = CHECKLISTS.find(([re]) => re.test(text));
  const list = found ? `<p>È un problema di <b>${found[1]}</b>. Controlla una cosa alla volta:</p><ul>${found[2].map((x) => `<li>${esc(x)}</li>`).join('')}</ul>` : '<p>Rileggi con calma il messaggio tecnico: di solito il nome dell\'errore dice già cosa è successo, e il numero dice la riga.</p>';
  return { ok: true, html: `Calma, piano piano… <p>${esc(info.body)}</p>${list}` };
}

// ---------- Gufo: il concetto chiave della lezione ----------
export function gufoHelp(lesson) {
  const text = lesson.explanation || '';
  const bold = [...text.matchAll(/\*\*([^*]{2,40})\*\*/g)].map((m) => m[1].trim());
  const code = [...text.matchAll(/`([^`\n]{1,30})`/g)].map((m) => m[1].trim()).filter((c) => !/\s{2,}/.test(c));
  const keys = [...new Set([...bold, ...code])].slice(0, 5);
  const phase = lesson.section?.title ? ` della sezione «${esc(lesson.section.title)}»` : '';
  return {
    ok: true,
    html: `Uh-uh! Qui il concetto chiave è <b>${esc(lesson.title.replace(/^Boss:\s*/, ''))}</b>${phase}.${keys.length ? ` Le parole da tenere a mente: ${keys.map((k) => `<code>${esc(k)}</code>`).join(', ')}.` : ''} Rileggi la Spiegazione pensando a come usarle nell'esercizio.`,
  };
}

// ---------- Volpe: la sintassi di un comando con un esempio diverso ----------
export function volpeHelp(language, lesson) {
  const card = pickSyntaxCard(language, `${lesson.title}\n${lesson.explanation || ''}\n${lesson.code || ''}`);
  if (!card) return { ok: false, html: 'Non ho schede di sintassi per questo linguaggio.' };
  return { ok: true, html: `Psst! Ecco come si scrive <b>${esc(card.title)}</b>, con un esempio diverso dal tuo esercizio:<pre class="code-block"><code>${esc(card.code)}</code></pre>` };
}

// ---------- Confronto atteso/ottenuto (usato da Gatto e Unicorno) ----------
export function parseExpectation(message) {
  const m = String(message || '');
  let i = m.lastIndexOf(', ottenuto ');
  let sep = ', ottenuto ';
  if (i === -1) {
    i = m.indexOf('\n\nOttenuto:\n');
    sep = '\n\nOttenuto:\n';
  }
  if (i === -1) return null;
  const expected = m.slice(0, i).replace(/^\s*Atteso:?\s*\n?|^\s*atteso\s*/i, '');
  return { expected, got: m.slice(i + sep.length) };
}

/** Prima posizione in cui due testi differiscono, con riga e colonna (1-based). */
export function firstDifference(a, b) {
  const n = Math.min(a.length, b.length);
  let i = 0;
  while (i < n && a[i] === b[i]) i++;
  if (i === a.length && i === b.length) return null;
  const before = a.slice(0, i);
  const line = before.split('\n').length;
  const col = i - before.lastIndexOf('\n');
  return { index: i, line, col };
}

function diagnose(expected, got) {
  const e = expected.trim();
  const g = got.trim();
  if (/^(None|null|nil|undefined|\(NULL\)|\(niente\)|)$/.test(g)) return 'Il risultato è vuoto: la funzione forse <b>non restituisce nulla</b> (manca un return?) o restituisce troppo presto.';
  if (e.toLowerCase() === g.toLowerCase()) return 'La differenza è solo tra <b>maiuscole e minuscole</b>.';
  if (e.replace(/\s+/g, '') === g.replace(/\s+/g, '')) return 'La differenza è solo negli <b>spazi o negli a capo</b>.';
  const ne = Number(e);
  const ng = Number(g);
  if (Number.isFinite(ne) && Number.isFinite(ng)) {
    if (Math.abs(ne - ng) === 1) return 'Il numero è sbagliato di <b>uno</b>: tipico errore sui confini di un ciclo (&lt; o &lt;=, partire da 0 o da 1).';
    if (Math.round(ne) === ne && Math.round(ng) !== ng) return 'Ottieni un numero con la virgola ma serve un intero: controlla il tipo di divisione.';
    if (ne === -ng) return 'Il <b>segno</b> è invertito.';
    return 'Il calcolo dà un numero diverso: segui a mano il codice con l\'esempio del test, passo per passo.';
  }
  const items = (s) => s.replace(/^[\[{(]|[\]})]$/g, '').split(/,\s*/).sort().join(',');
  if (/^[\[{(]/.test(e) && items(e) === items(g)) return 'Gli elementi sono quelli giusti ma <b>nell\'ordine sbagliato</b>.';
  if (/^[\[{(]/.test(e) && /^[\[{(]/.test(g)) return e.length > g.length ? 'Nel risultato <b>mancano degli elementi</b>: forse una condizione è troppo severa o il ciclo si ferma prima.' : 'Nel risultato ci sono <b>elementi in più</b>: forse una condizione lascia passare troppo.';
  return null;
}

// ---------- Gatto del debug: perché non funziona (senza soluzione) ----------
export function gattoHelp(language, verdict) {
  if (verdict.timedOut) return { ok: true, html: 'Miao. Il programma <b>non finisce mai</b>: c\'è un ciclo (o una ricorsione) che non si ferma. Trova la condizione che dovrebbe diventare falsa e controlla che la variabile cambi davvero a ogni giro.' };
  const err = firstError(verdict);
  if (err) {
    const info = describeFailure(language, verdict);
    const where = err.inTests ? 'durante i test: il tuo codice viene caricato, ma quando i test lo usano qualcosa si rompe (spesso un nome di funzione diverso da quello richiesto, o un parametro in meno).' : err.line ? `alla riga ${err.line}.` : 'mentre il programma girava.';
    return { ok: true, html: `Miao. Il codice si ferma ${where}<p>${esc(info.body)}</p><p>Correggi quel punto e riprova: gli altri test potrebbero già andare bene.</p>` };
  }
  const failed = (verdict.tests || []).filter((t) => !t.ok);
  if (!failed.length) return { ok: false, html: 'Miao? Non vedo test falliti da analizzare.' };
  const lines = failed.slice(0, 3).map((t) => {
    const ex = parseExpectation(t.message);
    const why = ex ? diagnose(ex.expected, ex.got) : null;
    return `<li>«${esc(t.name)}»: ${why || 'il risultato non coincide con quello atteso; prova a seguire il codice a mano con i valori di questo test.'}</li>`;
  });
  const passed = (verdict.tests || []).filter((t) => t.ok).length;
  return { ok: true, html: `Miao. Il codice gira, ma ${failed.length} test su ${verdict.tests.length} non tornano${passed ? ` (${passed} vanno già bene: la base è giusta!)` : ''}:<ul>${lines.join('')}</ul>` };
}

// ---------- Unicorno: dove divergono atteso e ottenuto ----------
export function unicornoHelp(verdict, { isPredict = false, prediction = '', actual = '' } = {}) {
  if (isPredict) {
    const a = String(prediction).trim().split('\n');
    const b = String(actual).trim().split('\n');
    const n = Math.max(a.length, b.length);
    for (let i = 0; i < n; i++) {
      if ((a[i] || '').trim() !== (b[i] || '').trim()) return { ok: true, html: `✨ La tua previsione è giusta fino alla riga ${i}: la <b>riga ${i + 1}</b> è la prima diversa. Riguarda cosa succede nel programma in quel punto.` };
    }
    return { ok: false, html: 'La previsione sembra già giusta!' };
  }
  const t = (verdict.tests || []).find((x) => !x.ok && parseExpectation(x.message));
  if (!t) return { ok: false, html: '✨ Non c\'è un confronto atteso/ottenuto da analizzare (prima correggi gli errori di esecuzione).' };
  const { expected, got } = parseExpectation(t.message);
  const d = firstDifference(expected, got);
  if (!d) return { ok: false, html: 'Atteso e ottenuto sembrano uguali.' };
  const mark = (s) => `${esc(s.slice(0, d.index))}<mark>${esc(s.slice(d.index, d.index + 1) || '∅')}</mark>${esc(s.slice(d.index + 1))}`;
  return {
    ok: true,
    html: `✨ Nel test «${esc(t.name)}» i risultati sono uguali per i primi ${d.index} caratteri, poi divergono${d.line > 1 ? ` (riga ${d.line}, colonna ${d.col})` : ` (carattere ${d.col})`}:<pre class="code-block diff">atteso:   ${mark(expected)}\nottenuto: ${mark(got)}</pre>`,
  };
}

/**
 * Abilità "aiuto" dei pet, per id (i dati dei pet sono in game/config.js).
 * ctx: { language, verdict, lesson, isPredict, prediction, needsVerdict }
 * Per aggiungere un pet con un aiuto nuovo: una voce in config.js + una funzione qui.
 */
export const PET_HELPS = {
  bug: { needsVerdict: true, run: (c) => bugHelp(c.verdict) },
  tartaruga: { needsVerdict: true, run: (c) => tartarugaHelp(c.language, c.verdict) },
  gufo: { needsVerdict: false, run: (c) => gufoHelp(c.lesson) },
  volpe: { needsVerdict: false, run: (c) => volpeHelp(c.language, c.lesson) },
  gatto: { needsVerdict: true, run: (c) => gattoHelp(c.language, c.verdict) },
  unicorno: { needsVerdict: true, run: (c) => unicornoHelp(c.verdict, { isPredict: c.isPredict, prediction: c.prediction, actual: c.verdict?.stdout }) },
};
