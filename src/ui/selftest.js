// Autoverifica dei contenuti: per ogni livello esegue DAVVERO la soluzione (deve passare)
// e il codice iniziale (non deve passare). Usata da `npm run validate`.
import { loadWorlds, loadLesson } from '../engine/content.js';
import { lintLesson, fillBlanks, countBlanks, BLANK_RE, shuffleLines } from '../engine/lesson-parser.js';
import { evaluate } from '../engine/test-protocol.js';
import { execute } from '../runtimes/registry.js';
import { esc } from './markdown.js';

async function checkLesson(world, n) {
  const l = await loadLesson(world.id, n);
  const problems = lintLesson(l);
  const rt = world.runtime;
  const run = (code, mode, tests = l.tests) => execute(rt, { code, tests, setup: l.setup, mode, timeout: l.timeout || undefined });
  const t0 = performance.now();
  try {
    if (l.type === 'predict') {
      const r = evaluate({ expectedOutput: null }, await run(l.code, 'run'), 'run');
      if (r.error || r.compileError || r.timedOut) problems.push(`il programma da prevedere va in errore: ${JSON.stringify(r.error || r.compileError || 'timeout')}`);
      if (!r.stdout.trim()) problems.push('il programma da prevedere non stampa nulla');
      if (l.solution && r.stdout.trim() !== l.solution.trim()) problems.push(`la "Soluzione" scritta (${JSON.stringify(l.solution)}) non coincide con l'output reale (${JSON.stringify(r.stdout.trim())})`);
    } else {
      // boss a fasi: la soluzione deve superare ogni fase separatamente
      const groups = l.phases?.length ? l.phases.map((p, i) => ({ name: `fase ${i + 1}`, tests: p.tests })) : [{ name: '', tests: l.tests }];
      for (const g of groups) {
        const sol = evaluate(l, await run(l.solution, 'test', g.tests));
        if (!sol.passed) {
          const why = sol.compileError || sol.error || (sol.timedOut ? 'timeout' : null) || sol.tests.filter((t) => !t.ok);
          problems.push(`la soluzione NON passa ${g.name}: ${JSON.stringify(why).slice(0, 600)}`);
        }
      }
      let starter = l.code;
      if (l.type === 'fill') {
        starter = fillBlanks(l.code, Array(countBlanks(l.code)).fill(''));
        const parts = l.code.split(BLANK_RE).map((p) => p.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
        if (!new RegExp('^' + parts.join('([\\s\\S]*?)') + '$').test(l.solution)) problems.push('fill: la soluzione non rispetta il modello con gli spazi');
      }
      if (l.type === 'order') {
        const lines = l.code.split('\n').filter((x) => x.trim());
        const sl = l.solution.split('\n').filter((x) => x.trim());
        if ([...lines].sort().join('\n') !== [...sl].sort().join('\n')) problems.push('order: le righe della soluzione non sono le stesse del codice');
        const idx = shuffleLines(lines, 7);
        starter = idx.map((i) => lines[i]).join('\n');
      }
      if (starter.trim()) {
        const st = evaluate(l, await run(starter, 'test', l.phases?.length ? l.phases[0].tests : l.tests));
        if (st.passed) problems.push('il codice iniziale passa già i test (esercizio troppo facile o test deboli)');
      }
    }
  } catch (e) {
    problems.push('eccezione: ' + e.message);
  }
  return { key: l.key, title: l.title, type: l.type, ok: problems.length === 0, problems, ms: Math.round(performance.now() - t0) };
}

export async function renderSelfTest(main, only) {
  const worlds = (await loadWorlds()).filter((w) => !only || only.split(',').includes(w.id));
  const results = [];
  window.__selftest = { done: false, results };
  main.innerHTML = `<h1>Autoverifica contenuti</h1><p class="muted">Esegue le soluzioni e i codici iniziali di ogni livello.</p><ol class="st-list"></ol><p class="st-sum loading">In corso</p>`;
  const list = main.querySelector('.st-list');
  for (const w of worlds) {
    for (let n = 1; n <= w.levelKeys.length; n++) {
      const r = await checkLesson(w, n);
      results.push(r);
      const li = document.createElement('li');
      li.innerHTML = `${r.ok ? '✔' : '✘'} <b>${esc(r.key)}</b> ${esc(r.title)} <span class="muted">(${r.type}, ${r.ms} ms)</span>${r.problems.length ? `<pre>${esc(r.problems.join('\n'))}</pre>` : ''}`;
      li.style.color = r.ok ? 'var(--good)' : 'var(--bad)';
      list.appendChild(li);
    }
  }
  const bad = results.filter((r) => !r.ok).length;
  const sum = main.querySelector('.st-sum');
  sum.classList.remove('loading');
  sum.textContent = `${results.length - bad}/${results.length} livelli OK`;
  window.__selftest.done = true;
}
