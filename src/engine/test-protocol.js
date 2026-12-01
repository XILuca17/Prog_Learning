// Protocollo comune dei test: ogni linguaggio stampa righe
//   ##TEST|OK|nome|
//   ##TEST|FAIL|nome|messaggio
// Il motore le separa dall'output normale del programma.

import { normalizeOutput } from './lesson-parser.js';

const MARK = '##TEST|';

export function splitTestOutput(stdout) {
  const tests = [];
  const plain = [];
  for (const line of String(stdout ?? '').split('\n')) {
    const i = line.indexOf(MARK);
    if (i !== -1) {
      if (i > 0) plain.push(line.slice(0, i));
      const parts = line.slice(i + MARK.length).split('|');
      const status = parts[0];
      const name = parts[1] || 'test';
      const msg = parts.slice(2).join('|').replace(/\\n/g, '\n');
      tests.push({ name, ok: status === 'OK', message: status === 'OK' ? '' : msg || 'test fallito' });
    } else plain.push(line);
  }
  return { tests, stdout: plain.join('\n') };
}

/**
 * Valuta il risultato di un'esecuzione rispetto alla lezione.
 * result: { stdout, stderr, exitCode, error, compileError, timedOut, memoryExceeded, tests? }
 */
export function evaluate(lesson, result, mode = 'test') {
  const { tests: marked, stdout } = splitTestOutput(result.stdout);
  const tests = [...(result.tests || []), ...marked];
  const verdict = {
    passed: false,
    tests,
    stdout,
    stderr: result.stderr || '',
    error: result.error || null,
    compileError: result.compileError || null,
    timedOut: !!result.timedOut,
    memoryExceeded: !!result.memoryExceeded,
    exitCode: result.exitCode ?? 0,
    durationMs: result.durationMs || 0,
    preview: result.preview,
  };
  if (verdict.compileError || verdict.timedOut || verdict.memoryExceeded) return verdict;

  if (lesson.expectedOutput != null) {
    const got = normalizeOutput(stdout);
    const want = normalizeOutput(lesson.expectedOutput);
    // elastico: spazi multipli o tabulazioni contano come un solo spazio
    const loose = (x) => x.split('\n').map((l) => l.replace(/[ \t]+/g, ' ').trim()).join('\n');
    const same = got === want || loose(got) === loose(want);
    tests.push({
      name: "L'output è corretto",
      ok: same,
      message: same ? '' : `Atteso:\n${want}\n\nOttenuto:\n${got || '(niente)'}`,
      kind: 'output',
    });
  }
  const hasTests = tests.length > 0;
  verdict.passed = hasTests && tests.every((t) => t.ok) && !verdict.error && (verdict.exitCode === 0 || verdict.exitCode == null);
  if (hasTests && tests.every((t) => t.ok) && !verdict.error && verdict.exitCode) {
    verdict.error = { message: `Il programma è terminato con codice di uscita ${verdict.exitCode}.` };
  }
  if (!hasTests && !verdict.error && mode === 'test') {
    verdict.error = { message: 'Nessun test è stato eseguito: forse il programma si è interrotto prima dei test.' };
  }
  return verdict;
}

/** Confronto per gli esercizi "prevedi l'output": entrambe le stringhe normalizzate. */
export function comparePrediction(prediction, actual) {
  const a = normalizeOutput(prediction).split('\n').map((l) => l.replace(/[ \t]+/g, ' ').trim()).join('\n');
  const b = normalizeOutput(actual).split('\n').map((l) => l.replace(/[ \t]+/g, ' ').trim()).join('\n');
  return a === b;
}
