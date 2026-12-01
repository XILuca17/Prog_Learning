// Schermata di un livello: lezione, esercizio, esecuzione, verifica, ricompense.
import { getSave, update, setDraft } from '../game/store.js';
import {
  completeLevel, scheduleMistake, reviewSuccess, checkBadges, playerLevel,
} from '../game/rules.js';
import { PV, PET } from '../game/config.js';
import { difficultyOf, newFight, takeDamage, registerSubmit, activePet, usesLeft, consumeUse } from '../game/pets.js';
import { bugHelp, tartarugaHelp, gufoHelp, volpeHelp, gattoHelp, unicornoHelp } from '../engine/pet-help.js';
import { petCanvas } from '../art/avatar.js';
import { keysFor, applyKey } from '../editor/keys.js';
import { parseAsciiTables, compareTables, queryIsOrdered, gridToText } from '../engine/table-compare.js';
import { getWorld, loadLesson, loadWorlds } from '../engine/content.js';
import { TYPE_LABELS, fillBlanks, countBlanks, shuffleLines, BLANK_RE } from '../engine/lesson-parser.js';
import { evaluate, comparePrediction } from '../engine/test-protocol.js';
import { describeFailure } from '../engine/errors.js';
import { execute, warmUp, RUNTIMES } from '../runtimes/registry.js';
import { buildDoc, renderInto } from '../runtimes/html.js';
import { createEditor, highlightToHTML } from '../editor/editor.js';
import { renderMarkdown, esc } from './markdown.js';
import { sprite } from '../art/sprites.js';
import { sfx } from '../audio/sfx.js';
import { modal, toast, confirmBox, confetti } from './shell.js';
import { isUnlocked } from './map.js';
import { isTouch, isPhone } from './device.js';
import { createStage } from './stage.js';
import { sectionPower } from '../game/rules.js';
import { bossFor } from '../art/bosses.js';
import { chestURL } from '../art/chest.js';
import { RARITY, SHOP_CATEGORIES } from '../game/rules.js';

// Una cassa del bottino: chiusa finché non la tocchi, poi trema, si illumina del colore della rarità e mostra il contenuto.
function chestHTML(c, i) {
  const r = RARITY[c.rarity];
  let loot;
  if (c.type === 'pet') {
    loot = c.duplicate
      ? `Pet: <b>${esc(c.pet.name)}</b> (doppione)<br>+${c.fragments} frammenti`
      : `Nuovo pet: <b>${esc(c.pet.name)}</b><br><small>${esc(c.pet.desc)}</small>`;
  } else if (c.item) loot = `${esc(SHOP_CATEGORIES[c.item.slot] || 'Cosmetico')}: <b>${esc(c.item.name)}</b>`;
  else if (c.boost) loot = `Boost: <b>${esc(c.boost.name)}</b>`;
  else loot = `+${c.points} punti`;
  const label = c.type === 'pet' ? 'Cassa dei pet' : 'Cassa dei cosmetici';
  return `<button type="button" class="chest" data-rarity="${r.id}" ${c.type === 'pet' ? `data-pet="${c.pet.id}"` : ''} style="--rar:${r.color};animation-delay:${i * 0.12}s" aria-label="${label}: tocca per aprirla">
    <span class="chest-kind">${label}</span>
    <img class="px chest-closed" src="${chestURL(r.color)}" alt="">
    <img class="px chest-open" src="${chestURL(r.color, true)}" alt="">
    <span class="chest-loot"><span class="pet-reveal"></span><span class="rar-name" style="color:${r.color}">${esc(r.name)}</span>${loot}</span>
  </button>`;
}


function hashStr(s) {
  let h = 2166136261;
  for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
  return h >>> 0;
}

let active = null; // pulizia della schermata precedente
export function leaveLevel() {
  if (active) active();
  active = null;
}

export async function renderLevel(main, worldId, n, { review = false } = {}) {
  leaveLevel();
  const save = getSave();
  const world = await getWorld(worldId);
  if (!world || !world.levelKeys[n - 1]) {
    main.innerHTML = `<p>Livello non trovato. <a href="#/">Torna ai mondi</a></p>`;
    return;
  }
  const lesson = await loadLesson(worldId, n);
  const key = lesson.key;
  const rtId = world.runtime;
  const rt = RUNTIMES[rtId];
  const editorLang = world.editor || rtId;
  const alreadyDone = !!save.levels[key]?.done;

  if (review && !save.review[key] && !alreadyDone) review = false;
  if (!review && !isUnlocked(save, world, n)) {
    main.innerHTML = `<div class="panel"><h1>${sprite('lock', { size: 20 })} Livello bloccato</h1><p>Completa prima il livello precedente.</p><a class="btn" href="#/mondo/${world.id}">Torna alla mappa</a></div>`;
    return;
  }
  const phases = lesson.phases || [];
  const isPhased = phases.length > 0;
  const state = {
    attempts: 0, fails: 0, hintsUsed: 0, hintsTotal: 0, solutionSeen: false, running: false, widget: null, lastVerdict: null,
    objectiveFails: 0, // errori sull'obiettivo attuale (per il Draghetto: "corretto al primo tentativo")
    lastPrediction: '',
    // fase del boss da cui ripartire (le vite tolte restano salvate)
    phase: isPhased && !alreadyDone ? Math.min(save.bossProgress?.[key] || 0, phases.length - 1) : 0,
  };
  const currentHints = () => (isPhased && phases[state.phase].hints.length ? phases[state.phase].hints : lesson.hints);
  const typeLabel = TYPE_LABELS[lesson.type] || lesson.type;
  const isPredict = lesson.type === 'predict';
  const isHtml = rt.where === 'iframe';

  main.innerHTML = `
    <div class="level-top">
      <a class="btn small ghost" href="${review ? '#/ripasso' : `#/mondo/${world.id}`}">← ${review ? 'Ripasso' : 'Mappa'}</a>
      <h1>${lesson.isBoss ? sprite('castle', { size: 28 }) + ' ' : ''}${esc(lesson.title)}</h1>
      <span class="chip">${esc(world.name)} · ${lesson.isBoss ? 'Boss' : `Livello ${n}`}</span>
      <span class="chip ${lesson.type === 'boss' ? 'bad' : ''}">${esc(typeLabel)}</span>
      ${review ? '<span class="chip good">Ripasso</span>' : ''}
      ${alreadyDone ? `<span class="chip good">${sprite('check', { size: 12 })} completato</span>` : ''}
    </div>
    <div class="stage-slot"></div>
    <div class="tabs" role="tablist">
      <button role="tab" aria-selected="true" data-tab="lesson">Lezione</button>
      <button role="tab" aria-selected="false" data-tab="code">${isPredict ? 'Prevedi' : 'Codice'}</button>
      <button role="tab" aria-selected="false" data-tab="result">Risultato <span class="tab-badge" aria-hidden="true"></span></button>
    </div>
    <div class="level-grid" data-tab="lesson">
      <section class="lesson-panel panel lesson" aria-label="Lezione"></section>
      <section class="work" aria-label="Esercizio">
        <div class="task-mobile"></div>
        <div class="widget"></div>
        <div class="keys" aria-label="Simboli rapidi"></div>
        <div class="toolbar">
          ${isPredict ? '' : `<button class="btn blue" data-act="run" title="Esegui (Ctrl+Invio)">${sprite('play', { size: 12 })} Esegui</button>`}
          <button class="btn green" data-act="check" title="${isPhased ? 'Attacca' : 'Verifica'} (Ctrl+Shift+Invio)">${isPhased ? `${sprite('sword', { size: 14 })} Attacca` : `${sprite('check', { size: 14 })} Verifica`}</button>
          <button class="btn" data-act="hint">${sprite('bulb', { size: 12 })} Suggerimento</button>
          <button class="btn pet-btn" data-act="pet" hidden></button>
          <span class="spacer"></span>
          ${isPredict ? '' : `<button class="btn small ghost" data-act="reset" title="Ripristina il codice iniziale">↺ Ripristina</button>`}
        </div>
        ${isTouch() ? '' : '<p class="shortcuts">Scorciatoie: <kbd>Ctrl/⌘</kbd>+<kbd>Invio</kbd> esegue · <kbd>Ctrl/⌘</kbd>+<kbd>Shift</kbd>+<kbd>Invio</kbd> verifica</p>'}
        <div class="status-line" aria-live="polite"></div>
        ${isHtml ? '<iframe class="preview" title="Anteprima della pagina" sandbox="allow-scripts"></iframe>' : ''}
        <div class="console" aria-live="polite">
          <div class="head">${sprite('play', { size: 10 })} Console</div>
          <div class="body"><p class="muted">Premi <b>Esegui</b> per provare il codice (non costa PV), <b>${isPhased ? 'Attacca' : 'Verifica'}</b> per i test.</p></div>
        </div>
        <div class="hints" aria-live="polite"></div>
        <div class="pet-help" aria-live="polite"></div>
      </section>
    </div>`;

  const $ = (sel) => main.querySelector(sel);
  const grid = $('.level-grid');
  const consoleBody = $('.console .body');
  const status = $('.status-line');
  const setStatus = (t) => (status.textContent = t || '');

  // Schede (telefono): Lezione / Codice / Risultato
  const showTab = (tab, { focus = false } = {}) => {
    grid.dataset.tab = tab;
    main.querySelectorAll('.tabs button').forEach((x) => x.setAttribute('aria-selected', String(x.dataset.tab === tab)));
    if (tab === 'code' && focus) state.widget?.focus?.();
    if (matchMedia('(max-width: 900px)').matches) main.querySelector('.tabs')?.scrollIntoView({ block: 'nearest' });
  };
  main.querySelectorAll('.tabs button').forEach((b) => b.addEventListener('click', () => showTab(b.dataset.tab, { focus: true })));

  // ----- Lezione -----
  const lessonEl = $('.lesson-panel');
  const parts = [];
  parts.push(`<div class="section-title">${sprite('bulb', { size: 12 })} Spiegazione</div>${await renderMarkdown(lesson.explanation, editorLang)}`);
  if (lesson.example)
    parts.push(`<div class="section-title">${sprite('eye', { size: 12 })} Esempio</div><pre class="code-block"><code>${await highlightToHTML(lesson.example, editorLang)}</code></pre>${
      lesson.exampleText.replace(/```[\s\S]*?```/g, '').trim() ? await renderMarkdown(lesson.exampleText.replace(/```[\s\S]*?```/g, '').trim(), editorLang) : ''
    }`);
  if (lesson.setup) parts.push(`<div class="section-title">${sprite('stack', { size: 12 })} Tabelle disponibili</div><pre class="code-block"><code>${await highlightToHTML(lesson.setup, 'sql')}</code></pre>`);
  parts.push(`<div class="section-title">${sprite('flag', { size: 12 })} Esercizio</div>${await renderMarkdown(lesson.task, editorLang)}`);
  if (isPhased) parts.push(`<div class="section-title">${sprite('skull', { size: 12 })} Le 3 vite del boss</div><ol class="boss-phases"></ol>`);
  lessonEl.innerHTML = parts.join('');
  const renderPhases = async () => {
    if (!isPhased) return;
    const items = [];
    for (const [i, ph] of phases.entries()) {
      const cls = i < state.phase ? 'done' : i === state.phase ? 'current' : 'locked';
      const body = i <= state.phase ? await renderMarkdown(ph.task, editorLang) : '<p>??? Togli prima la vita precedente.</p>';
      items.push(`<li class="${cls}"><b>${i < state.phase ? '✔' : i === state.phase ? '⚔' : '🔒'} Vita ${i + 1}</b>${body}</li>`);
    }
    lessonEl.querySelector('.boss-phases').innerHTML = items.join('');
    const cur = phases[state.phase];
    main.querySelector('.task-mobile').innerHTML = `<div class="hint" style="border-style:solid"><b>Obiettivo ${state.phase + 1}/${phases.length}</b>${await renderMarkdown(cur.task, editorLang)}</div>`;
  };
  await renderPhases();

  // ----- PV: boss fight (PV pieni a ogni nuova fight) o livello normale (PV del personaggio) -----
  const inFight = isPhased;
  if (inFight && getSave().fight?.key !== key) {
    // nuova fight: PV pieni; se si era lasciata a metà un'altra fight, quella viene abbandonata
    update((s) => {
      if (s.fight && s.fight.key !== key && s.bossProgress) delete s.bossProgress[s.fight.key];
      s.fight = newFight(key);
    });
    if (state.phase > 0 && getSave().bossProgress?.[key] == null) state.phase = 0;
  }
  const pvHolder = () => (inFight ? getSave().fight : getSave());
  const difficulty = difficultyOf(lesson.section?.index ?? 0, world.sections?.length || 1);

  // ----- Palco animato -----
  const bossLives = isPhased ? phases.length : 0;
  const power = lesson.isBoss ? sectionPower(save, world, lesson.section) : 0;
  const stage = createStage(main.querySelector('.stage-slot'), { world, lesson, bossLives, bossLivesLeft: bossLives - state.phase, power, pv: pvHolder().pv });
  const bossInfo = bossFor(lesson);
  stage.intro(isPhased ? `${bossInfo.name}: «${bossInfo.taunt}»` : `Livello ${n}: si parte!`);
  const goCode = document.createElement('button');
  goCode.className = 'btn green go-code';
  goCode.textContent = isPredict ? 'Vai a prevedere →' : 'Vai al codice →';
  goCode.style.marginTop = '8px';
  goCode.addEventListener('click', () => main.querySelector('.tabs button[data-tab="code"]').click());
  if (matchMedia('(max-width: 900px)').matches) lessonEl.appendChild(goCode);

  // ----- Runtime: precaricamento -----
  setStatus(rt.where === 'local' ? 'Controllo il runner locale…' : 'Preparo il linguaggio…');
  warmUp(rtId, (text, p) => setStatus(text ? `${text}${p && p < 1 ? ` ${Math.round(p * 100)}%` : ''}` : 'Pronto ✓'))
    .then((info) => {
      if (rt.where === 'local') {
        if (!info.ok) setStatus('⚠ Runner locale non attivo: puoi leggere la lezione, ma per eseguire serve "npm start" sul Mac.');
        else if (info.languages?.[rtId] && !info.languages[rtId].available) setStatus(`⚠ Sul Mac manca la toolchain: ${info.languages[rtId].install || ''}`);
        else setStatus(`Pronto ✓ (runner locale${info.languages?.[rtId]?.version ? ` · ${info.languages[rtId].version}` : ''})`);
      } else setStatus('Pronto ✓');
    })
    .catch((e) => setStatus(`⚠ ${e.message}`));

  // ----- Widget dell'esercizio -----
  const widgetEl = $('.widget');
  const draftKey = key;
  const saveDraft = (v) => setDraft(draftKey, v); // salvata con un attimo di ritardo, e subito alla chiusura
  const draft = save.drafts[draftKey];
  let previewTimer = null;
  const preview = $('.preview');
  const refreshPreview = (code) => {
    if (!preview) return;
    clearTimeout(previewTimer);
    previewTimer = setTimeout(() => renderInto(preview, buildDoc(code)), 300);
  };

  if (lesson.type === 'fill') state.widget = makeFill(widgetEl, lesson, draft, saveDraft, editorLang);
  else if (lesson.type === 'order') state.widget = makeOrder(widgetEl, lesson, draft, saveDraft, hashStr(key));
  else if (isPredict && rtId === 'sql') state.widget = await makeTablePredict(widgetEl, lesson, draft, saveDraft, editorLang);
  else if (isPredict) state.widget = await makePredict(widgetEl, lesson, draft, saveDraft, editorLang);
  else {
    const wrap = document.createElement('div');
    wrap.className = 'editor-wrap';
    widgetEl.appendChild(wrap);
    const ed = await createEditor(wrap, {
      doc: typeof draft === 'string' ? draft : lesson.code,
      language: editorLang,
      indent: world.indent || '    ',
      placeholder: 'Scrivi qui il tuo codice…',
      onChange: (v) => {
        saveDraft(v);
        if (isHtml) refreshPreview(v);
      },
    });
    state.widget = {
      getCode: () => ed.value,
      reset: () => (ed.value = lesson.code),
      showSolution: () => (ed.value = lesson.solution),
      setErrorLine: (l) => ed.setErrorLine(l),
      focus: () => ed.focus(),
      insert: (t) => ed.insert(t),
      insertPair: (a, b) => ed.insertPair(a, b),
      command: (c) => ed.command(c),
      destroy: () => ed.destroy(),
    };
    if (isHtml) refreshPreview(ed.value);
  }

  // Barra simboli per il telefono
  if (state.widget.insert) {
    const kb = $('.keys');
    const keys = keysFor(rtId).filter((k) => state.widget.command || !['undo', 'redo', 'left', 'right'].includes(k.k));
    kb.innerHTML = keys.map((k, i) => `<button type="button" data-k="${i}" class="${k.label.length > 3 ? 'wide' : ''}" aria-label="${esc(k.aria)}">${esc(k.label)}</button>`).join('');
    // pointerdown + preventDefault: il tocco non toglie il focus all'editor, quindi la tastiera resta aperta
    kb.addEventListener('pointerdown', (e) => {
      const b = e.target.closest('button[data-k]');
      if (!b) return;
      e.preventDefault();
      applyKey(state.widget, keys[Number(b.dataset.k)].k, world.indent || '    ');
    });
    kb.addEventListener('click', (e) => e.preventDefault());
  }

  // ----- Console -----
  const showResult = (verdict, { mode }) => {
    const out = [];
    const fail = !verdict.passed && mode === 'test';
    const problem = verdict.compileError || verdict.error || verdict.timedOut || verdict.memoryExceeded;
    if (problem) {
      const d = describeFailure(rtId, verdict);
      out.push(`<div class="explain" role="alert"><h4>✘ ${esc(d.title)}</h4><p>${esc(d.body)}</p>${d.next ? `<p class="next-step"><b>Cosa fare ora:</b> ${esc(d.next)}</p>` : ''}${d.technical ? `<details><summary>Messaggio tecnico</summary><pre>${esc(d.technical)}</pre></details>` : ''}</div>`);
      state.widget.setErrorLine?.(d.line || null);
    } else state.widget.setErrorLine?.(null);
    if (mode === 'test' && verdict.tests.length) {
      out.push(
        `<ul class="tests">${verdict.tests
          .map((t) => `<li><span class="${t.ok ? 'ok' : 'ko'}">${t.ok ? '✔' : '✘'}</span><div>${esc(t.name)}${t.ok ? '' : `<pre>${esc(t.message)}</pre>`}</div></li>`)
          .join('')}</ul>`,
      );
    }
    if (mode === 'test' && verdict.passed) out.unshift(`<div class="explain good"><h4>✔ Tutti i test superati!</h4></div>`);
    else if (fail && !problem) {
      const d = describeFailure(rtId, verdict);
      out.unshift(`<div class="explain" role="alert"><h4>✘ ${esc(d.title)}</h4><p>${esc(d.body)}</p>${d.next ? `<p class="next-step"><b>Cosa fare ora:</b> ${esc(d.next)}</p>` : ''}</div>`);
    }
    // negli esercizi "prevedi" l'output reale si mostra solo a risposta giusta (o soluzione vista): altrimenti svelerebbe la risposta
    const hideOutput = isPredict && !verdict.passed && !state.solutionSeen;
    if (verdict.stdout && !hideOutput) out.push(`<pre class="stdout">${esc(verdict.stdout)}</pre>`);
    if (verdict.stderr && !verdict.compileError) out.push(`<pre class="stderr">${esc(verdict.stderr)}</pre>`);
    if (!verdict.stdout && !problem && mode === 'run' && !isHtml) out.push('<p class="muted">(il programma non ha stampato nulla)</p>');
    if (isHtml && mode === 'run') out.push('<p class="muted">Guarda l\'anteprima qui sopra.</p>');
    out.push(`<p class="muted" style="font-size:12px">${verdict.durationMs ? `${verdict.durationMs} ms` : ''}</p>`);
    consoleBody.innerHTML = out.join('');
    // telefono: si passa da solo alla scheda Risultato (con ✔ / ✘ sulla linguetta)
    const badge = main.querySelector('.tabs .tab-badge');
    if (badge) badge.textContent = mode === 'test' ? (verdict.passed ? '✔' : '✘') : problem ? '✘' : '•';
    if (matchMedia('(max-width: 900px)').matches) showTab('result');
  };

  const runCode = async (mode) => {
    if (state.running) return null;
    state.running = true;
    main.querySelectorAll('.toolbar .btn').forEach((b) => (b.disabled = true));
    consoleBody.innerHTML = '<p class="loading">Esecuzione</p>';
    sfx('run');
    try {
      const code = state.widget.getCode();
      const tests = isPhased ? phases[state.phase].tests : lesson.tests;
      const res = await execute(rtId, { code, tests, setup: lesson.setup, mode, timeout: lesson.timeout || undefined }, { onStatus: (t) => setStatus(t) });
      setStatus('');
      if (isHtml && res.preview && preview) renderInto(preview, res.preview);
      return res;
    } finally {
      state.running = false;
      main.querySelectorAll('.toolbar .btn').forEach((b) => (b.disabled = false));
    }
  };

  const onRun = async () => {
    if (state.checking) return;
    const res = await runCode('run');
    if (!res) return;
    const v = evaluate({ expectedOutput: null }, res, 'run');
    state.lastVerdict = v;
    showResult(v, { mode: 'run' });
    refreshPetButton();
  };

  const doCheck = async () => {
    let verdict;
    if (isPredict) {
      const prediction = state.widget.getPrediction();
      if (!prediction.trim()) {
        toast(state.widget.isTable ? 'Compila prima la tabella con il risultato che ti aspetti.' : 'Scrivi prima cosa pensi che stampi il programma.', { icon: 'eye' });
        return;
      }
      state.lastPrediction = prediction;
      const res = await runCode('run');
      if (!res) return;
      verdict = evaluate({ expectedOutput: null }, res, 'run');
      const problem = verdict.compileError || verdict.error || verdict.timedOut;
      let ok;
      let message = 'L\'output reale è diverso. Rileggi il codice riga per riga.';
      if (state.widget.isTable) {
        // confronto elastico tra la tabella compilata e quella reale (ultima tabella stampata)
        const tables = parseAsciiTables(verdict.stdout);
        const cmp = compareTables(state.widget.getTable(), tables[tables.length - 1], { ordered: queryIsOrdered(lesson.code) });
        ok = !problem && cmp.ok;
        state.tableDiff = cmp.diff;
        message = cmp.reason;
      } else ok = !problem && comparePrediction(prediction, verdict.stdout);
      verdict.tests = [{ name: state.widget.isTable ? 'La tua tabella coincide con il risultato reale' : 'La tua previsione coincide con l\'output reale', ok, message: ok ? '' : message }];
      verdict.passed = ok;
      if (ok || state.solutionSeen) state.widget.reveal(verdict.stdout);
    } else {
      const res = await runCode('test');
      if (!res) return;
      verdict = evaluate(lesson, res);
    }
    state.attempts += 1;
    state.lastVerdict = verdict;
    update((s) => (s.stats.checks += 1));
    refreshPetButton();
    const runnerMissing = verdict.error?.kind === 'runner' || verdict.error?.kind === 'runtime';
    // Draghetto: consegne corrette al primo tentativo di fila ridanno PV
    if (!runnerMissing) {
      let healed = 0;
      update((s) => {
        const holder = inFight ? s.fight : s;
        healed = registerSubmit(s, holder, verdict.passed, state.objectiveFails === 0);
      });
      if (healed) {
        stage.setPV(pvHolder().pv, healed);
        stage.petSays(`3 colpi perfetti di fila: +${healed} PV!`);
      }
    }
    if (verdict.passed && isPhased && state.phase < phases.length - 1) return phaseCleared(verdict);
    if (verdict.passed) return win(verdict);
    // sconfitta
    sfx('fail');
    state.fails += 1;
    stage.hurt();
    showResult(verdict, { mode: 'test' });
    main.querySelector('.work').classList.add('shake');
    setTimeout(() => main.querySelector('.work')?.classList.remove('shake'), 500);
    if (runnerMissing) return;
    state.objectiveFails += 1;
    let hit;
    update((s) => {
      s.stats.fails += 1;
      hit = takeDamage(inFight ? s.fight : s, activePet(s), inFight);
      scheduleMistake(s, key);
    });
    if (hit.blocked) {
      stage.petSays('ho parato il colpo!');
      toast('Il <b>Golem</b> ha annullato il danno!', { icon: 'sword' });
    } else {
      stage.setPV(hit.pv, -hit.damage);
      setTimeout(() => sfx('hurt'), 250);
      if (hit.revived) {
        stage.petSays(`rinasci con ${hit.pv} PV!`);
        toast(`La <b>Fenice</b> ti ha rianimato con ${hit.pv} PV!`, { icon: 'flame' });
      }
    }
    if (hit.ko) await knockOut();
    if (state.attempts === 2 && state.hintsUsed === 0 && currentHints().length) toast('Bloccato? Prova un <b>suggerimento</b>!', { icon: 'bulb' });
  };

  // 0 PV: nella boss fight si ricomincia da capo (boss con PV pieni, tu con PV pieni);
  // in un livello normale ti rialzi con PV pieni.
  const knockOut = async () => {
    await stage.ko();
    if (inFight) {
      update((s) => {
        s.fight = newFight(key);
        if (s.bossProgress) delete s.bossProgress[key];
      });
      state.phase = 0;
      state.objectiveFails = 0;
      stage.setLives(phases.length);
      stage.setPV(PV.max);
      await renderPhases();
      await renderHints();
      toast('<b>K.O.!</b> La boss fight ricomincia: il boss torna con tutti i PV, e anche tu.', { icon: 'skull' });
    } else {
      update((s) => (s.pv = PV.max));
      stage.setPV(PV.max);
      toast('<b>K.O.!</b> Ti rialzi con tutti i PV. Rileggi la spiegazione e riprova!', { icon: 'skull' });
    }
  };

  const phaseCleared = async (verdict) => {
    showResult(verdict, { mode: 'test' });
    await stage.hit();
    state.phase += 1;
    state.objectiveFails = 0;
    if (!alreadyDone && !review) update((s) => ((s.bossProgress = s.bossProgress || {})[key] = state.phase));
    state.hintsTotal += state.hintsUsed;
    state.hintsUsed = 0;
    await renderPhases();
    await renderHints();
    const bossLeft = Math.round((PV.bossMax * (phases.length - state.phase)) / phases.length);
    toast(`Colpito! Al boss restano <b>${bossLeft} PV</b>. Nuovo obiettivo sbloccato.`, { icon: 'sword' });
    main.querySelector('.task-mobile')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };

  // Un solo controllo alla volta: il pulsante resta bloccato finché verifica, danni,
  // animazioni e ricompense non sono finiti (niente doppi colpi, danni o premi duplicati).
  const setChecking = (on) => {
    state.checking = on;
    main.querySelectorAll('[data-act="check"], [data-act="pet"], [data-act="hint"], [data-act="run"]').forEach((b) => {
      if (on) b.setAttribute('aria-disabled', 'true');
      else b.removeAttribute('aria-disabled');
      b.classList.toggle('busy', on);
    });
  };
  const onCheck = async () => {
    if (state.checking || state.won || state.running) return;
    setChecking(true);
    try {
      await doCheck();
    } catch (e) {
      console.error(e);
      toast('Qualcosa è andato storto durante la verifica. Riprova: il tuo codice è salvato.', { icon: 'bug' });
    } finally {
      setChecking(false);
    }
  };

  const win = async (verdict) => {
    if (state.won) return;
    state.won = true;
    showResult(verdict, { mode: 'test' });
    if (isPhased) await stage.hit('K.O.!');
    await stage.celebrate();
    let rewards;
    let badges = [];
    let reviewOutcome = null;
    let levelUp = false;
    update((s) => {
      const before = playerLevel(s.xp);
      if (s.bossProgress) delete s.bossProgress[key];
      if (inFight) s.fight = null;
      rewards = completeLevel(s, { key, type: lesson.type, baseXp: lesson.xp, attempts: state.fails + 1, hintsUsed: state.hintsTotal + state.hintsUsed, solutionSeen: state.solutionSeen, isReview: review, difficulty });
      if (review || s.review[key]) {
        if (review) {
          reviewOutcome = reviewSuccess(s, key);
          s.stats.reviewsDone = (s.stats.reviewsDone || 0) + 1;
        }
      }
      levelUp = playerLevel(s.xp) > before;
      delete s.drafts[key];
    }, { backup: true });
    loadWorlds().then((worlds) => {
      update((s) => (badges = checkBadges(s, worlds)));
      showWinModal(rewards, badges, levelUp, reviewOutcome);
    });
  };

  const showWinModal = (rewards, badges, levelUp, reviewOutcome) => {
    sfx(lesson.isBoss ? 'levelup' : 'success');
    confetti(getSave().profile.avatar.effect);
    const stars = Array.from({ length: 3 }, (_, i) => `<img class="px" src="" data-star="${i < rewards.stars ? 'star' : 'starEmpty'}" style="animation-delay:${i * 0.15}s" alt="">`).join('');
    const nextN = n + 1;
    const hasNext = !!world.levelKeys[nextN - 1];
    const m = modal(
      `<h2>${lesson.isBoss ? 'Boss sconfitto!' : review ? 'Ripasso riuscito!' : 'Livello completato!'}</h2>
       <div class="big-stars" aria-label="${rewards.stars} stelle su 3">${stars}</div>
       <div class="rewards">
         <span>+${rewards.xp} XP</span>
         <span>${sprite('coin', { size: 18 })} +${rewards.earned} punti</span>
         ${rewards.streak.extended ? `<span>${sprite('flame', { size: 18 })} ${rewards.streak.current}</span>` : ''}
       </div>
       ${reviewOutcome === 'mastered' ? '<p>Argomento padroneggiato: esce dal ripasso!</p>' : ''}
       ${levelUp ? `<p class="pixel" style="color:var(--accent);font-size:11px">LEVEL UP! Ora sei LV ${playerLevel(getSave().xp)}</p>` : ''}
       ${state.solutionSeen ? '<p class="muted">Hai guardato la soluzione: ricompensa ridotta. Riprova più avanti per le 3 stelle!</p>' : ''}
       ${rewards.chests.length ? `<h3 class="pixel chest-title">Bottino del boss (${esc(difficulty)}): apri le casse!</h3><div class="chests">${rewards.chests.map((c, i) => chestHTML(c, i)).join('')}</div>` : ''}
       ${badges.map((b) => `<p>${sprite(b.icon, { size: 22 })} Nuovo badge: <b>${esc(b.name)}</b></p>`).join('')}
       <div class="actions">
         ${review ? '<a class="btn green" href="#/ripasso">Continua il ripasso</a>' : hasNext ? `<a class="btn green" href="#/livello/${world.id}/${nextN}">Prossimo livello →</a>` : `<a class="btn green" href="#/">Scegli un altro mondo</a>`}
         <a class="btn ghost" href="#/mondo/${world.id}">Mappa</a>
         <button class="btn ghost small" data-close>Resta qui</button>
       </div>`,
      { label: 'Ricompense' },
    );
    import('../art/sprites.js').then(({ spriteURL }) => m.el.querySelectorAll('[data-star]').forEach((img) => (img.src = spriteURL(img.dataset.star))));
    m.el.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => m.close()));
    m.el.querySelector('[data-close]').onclick = () => m.close();
    if (badges.length) setTimeout(() => sfx('badge'), 700);
    m.el.querySelectorAll('.chest').forEach((ch) =>
      ch.addEventListener('click', () => {
        if (ch.classList.contains('open')) return;
        ch.classList.add('shake');
        sfx('click');
        setTimeout(() => {
          ch.classList.remove('shake');
          ch.classList.add('open');
          if (ch.dataset.pet) {
            const pc = petCanvas(ch.dataset.pet, 5, 'pet');
            if (pc) ch.querySelector('.pet-reveal').appendChild(pc);
          }
          const r = ch.dataset.rarity;
          sfx(r === 'leggendario' || r === 'unico' ? 'levelup' : r === 'epico' || r === 'raro' ? 'badge' : 'coin');
          if (r !== 'comune') confetti(r === 'unico' || r === 'leggendario' ? 'fuochi' : 'stelle');
        }, getSave().settings.animations ? 650 : 0);
      }),
    );
  };

  // ----- Suggerimenti -----
  const hintsEl = $('.hints');
  const renderHints = async () => {
    const hintList = currentHints();
    const shown = hintList.slice(0, state.hintsUsed);
    const html = [];
    for (let i = 0; i < shown.length; i++) html.push(`<div class="hint"><b>Suggerimento ${i + 1}/${hintList.length}</b>${await renderMarkdown(shown[i], editorLang)}</div>`);
    if (state.solutionSeen && lesson.solution)
      html.push(`<div class="hint"><b>Soluzione</b><pre class="code-block"><code>${await highlightToHTML(lesson.solution, editorLang)}</code></pre><p class="muted">Ora prova a scriverla (o ricopiarla) tu e premi Verifica: capire il perché vale più delle stelle!</p></div>`);
    hintsEl.innerHTML = html.join('');
    const hb = main.querySelector('[data-act="hint"]');
    if (state.hintsUsed >= hintList.length) {
      hb.innerHTML = state.solutionSeen ? `${sprite('bulb', { size: 12 })} Soluzione mostrata` : `${sprite('eye', { size: 12 })} Mostra soluzione`;
      hb.disabled = state.solutionSeen;
    } else hb.innerHTML = `${sprite('bulb', { size: 12 })} Suggerimento (${state.hintsUsed}/${hintList.length})`;
  };
  const onHint = async () => {
    if (state.checking) return;
    if (state.hintsUsed < currentHints().length) {
      state.hintsUsed++;
      sfx('hint');
    } else if (!state.solutionSeen) {
      const ok = await confirmBox('Vuoi vedere la soluzione? Il livello darà meno ricompense (1 stella e pochi punti).', { ok: 'Mostra', cancel: 'Ci provo ancora' });
      if (!ok) return;
      state.solutionSeen = true;
      if (isPredict) {
        const res = await runCode('run');
        if (res) state.widget.reveal(evaluate({ expectedOutput: null }, res, 'run').stdout || '(niente)');
      }
      else if (lesson.type === 'fill' || lesson.type === 'order') state.widget.showSolution?.();
    }
    await renderHints();
    hintsEl.lastElementChild?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  };
  await renderHints();

  // ----- Aiuto del pet equipaggiato (non riduce le stelle, non mostra mai la soluzione) -----
  const petHelpEl = $('.pet-help');
  const petBtn = $('[data-act="pet"]');
  const NEEDS_VERDICT = { bug: true, tartaruga: true, gatto: true, unicorno: true };
  const refreshPetButton = () => {
    const s = getSave();
    const pet = activePet(s);
    if (!pet || pet.kind !== 'help') {
      petBtn.hidden = true;
      return;
    }
    const left = usesLeft(s, key, inFight ? s.fight : null);
    petBtn.hidden = false;
    petBtn.disabled = left <= 0;
    petBtn.innerHTML = `🐾 ${esc(pet.name)} (${left})`;
    petBtn.title = pet.desc;
  };
  const showPetBubble = (pet, html) => {
    petHelpEl.innerHTML = `<div class="hint pet-bubble" style="--rar:${RARITY[pet.rarity].color}"><div class="pet-face"></div><div><b>${esc(pet.name)}</b><div>${html}</div></div></div>`;
    const c = petCanvas(pet.id, 4, 'pet');
    if (c) petHelpEl.querySelector('.pet-face').appendChild(c);
    petHelpEl.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  };
  const onPet = () => {
    if (state.checking) return;
    const s = getSave();
    const pet = activePet(s);
    if (!pet || usesLeft(s, key, inFight ? s.fight : null) <= 0) return;
    const v = state.lastVerdict;
    if (NEEDS_VERDICT[pet.id] && (!v || v.passed)) {
      showPetBubble(pet, 'Prima prova il codice (Esegui o ' + (isPhased ? 'Attacca' : 'Verifica') + '): ti aiuto quando qualcosa va storto. L\'uso non è stato consumato.');
      return;
    }
    let help;
    if (pet.id === 'bug') help = bugHelp(v);
    else if (pet.id === 'tartaruga') help = tartarugaHelp(rtId, v);
    else if (pet.id === 'gufo') help = gufoHelp(lesson);
    else if (pet.id === 'volpe') help = volpeHelp(rtId, lesson);
    else if (pet.id === 'gatto') help = gattoHelp(rtId, v);
    else if (pet.id === 'unicorno' && state.widget.isTable)
      help = state.tableDiff
        ? { ok: true, html: `✨ La tua tabella è giusta fino a qui: la prima cella diversa è nella <b>riga ${state.tableDiff.row}</b>${state.tableDiff.row === 0 ? ' (intestazioni)' : ''}, <b>colonna ${state.tableDiff.col}</b>.` }
        : { ok: false, html: '✨ Non c\'è una cella precisa da indicare: controlla il numero di righe e di colonne.' };
    else if (pet.id === 'unicorno') help = unicornoHelp(v, { isPredict, prediction: state.lastPrediction, actual: v.stdout });
    if (!help) return;
    if (help.ok) {
      update((st) => consumeUse(st, key, inFight ? st.fight : null));
      sfx('hint');
      if (help.line) state.widget.setErrorLine?.(help.line);
    }
    showPetBubble(pet, help.html + (help.ok ? '' : '<p class="muted">(uso non consumato)</p>'));
    refreshPetButton();
  };
  petBtn.addEventListener('click', onPet);
  refreshPetButton();

  // ----- Pulsanti e scorciatoie -----
  main.querySelector('[data-act="run"]')?.addEventListener('click', onRun);
  main.querySelector('[data-act="check"]').addEventListener('click', onCheck);
  main.querySelector('[data-act="hint"]').addEventListener('click', onHint);
  main.querySelector('[data-act="reset"]')?.addEventListener('click', async () => {
    if (await confirmBox('Ripristinare il codice iniziale? Le tue modifiche andranno perse.', { ok: 'Ripristina' })) {
      state.widget.reset();
      update((s) => delete s.drafts[key]);
    }
  });
  const onKey = (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
      e.preventDefault();
      if (e.shiftKey || isPredict) onCheck();
      else onRun();
    }
  };
  document.addEventListener('keydown', onKey);
  active = () => {
    document.removeEventListener('keydown', onKey);
    state.widget?.destroy?.();
    stage.destroy();
    clearTimeout(previewTimer);
  };
}

// ================= Widget =================

function makeFill(el, lesson, draft, saveDraft) {
  const n = countBlanks(lesson.code);
  const answers = Array.isArray(draft) ? draft.slice(0, n) : Array(n).fill('');
  let k = 0;
  const lines = lesson.code.split('\n').map((line, i) => {
    const pieces = line.split(BLANK_RE);
    const html = pieces
      .map((p, j) => {
        let s = esc(p);
        if (j < pieces.length - 1) {
          const idx = k++;
          s += `<input type="text" data-i="${idx}" aria-label="Spazio ${idx + 1}" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="next" value="${esc(answers[idx] || '')}" size="${Math.max(4, (answers[idx] || '').length + 1)}">`;
        }
        return s;
      })
      .join('');
    return `<span class="ln" data-n="${i + 1}">${html}</span>`;
  });
  el.innerHTML = `<div class="fill-code">${lines.join('')}</div><p class="muted" style="font-size:13px">${isTouch() ? 'Tocca uno spazio evidenziato e scrivi. "Avanti" sulla tastiera passa al successivo.' : 'Scrivi negli spazi evidenziati. Tab o Invio per passare al successivo.'}</p>`;
  const inputs = [...el.querySelectorAll('input')];
  inputs.forEach((inp, i) =>
    inp.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' && !e.ctrlKey && !e.metaKey) {
        e.preventDefault();
        (inputs[i + 1] || inp).focus();
        if (!inputs[i + 1]) inp.blur();
      }
    }),
  );
  inputs.forEach((inp) =>
    inp.addEventListener('input', () => {
      answers[Number(inp.dataset.i)] = inp.value;
      inp.size = Math.max(4, inp.value.length + 1);
      saveDraft([...answers]);
    }),
  );
  // Soluzione: ricava le risposte confrontando modello e soluzione.
  const solutionAnswers = () => {
    const parts = lesson.code.split(BLANK_RE).map((p) => p.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
    const re = new RegExp('^' + parts.join('([\\s\\S]*?)') + '$');
    const m = lesson.solution.match(re);
    return m ? m.slice(1) : null;
  };
  return {
    getCode: () => fillBlanks(lesson.code, inputs.map((i) => i.value)),
    reset: () => inputs.forEach((i) => (i.value = '')),
    showSolution: () => {
      const a = solutionAnswers();
      if (a) inputs.forEach((inp, i) => (inp.value = a[i] ?? ''));
    },
    focus: () => inputs[0]?.focus(),
    insert: (t) => {
      const a = document.activeElement;
      if (a && inputs.includes(a)) {
        const s = a.selectionStart;
        a.value = a.value.slice(0, s) + t + a.value.slice(a.selectionEnd);
        a.selectionStart = a.selectionEnd = s + t.length;
        a.dispatchEvent(new Event('input'));
      }
    },
  };
}

function makeOrder(el, lesson, draft, saveDraft, seed) {
  const lines = lesson.code.split('\n').filter((l) => l.trim() !== '');
  let order = Array.isArray(draft) && draft.length === lines.length ? draft : shuffleLines(lines, seed);
  const render = () => {
    el.innerHTML = `<p class="muted" style="font-size:13px;margin:0 0 8px">${isTouch() ? 'Tieni premuta una riga e trascinala, oppure usa le frecce ▲▼.' : 'Trascina le righe con il mouse (o usa le frecce) per metterle nell\'ordine giusto.'} Il rientro è già corretto.</p>
      <ol class="order-list">${order
        .map(
          (li, pos) => `<li data-pos="${pos}" draggable="true">
            <span class="arrows"><button type="button" data-up="${pos}" aria-label="Sposta su">▲</button><button type="button" data-down="${pos}" aria-label="Sposta giù">▼</button></span>
            <pre>${esc(lines[li])}</pre><span class="handle" aria-hidden="true">⠿</span></li>`,
        )
        .join('')}</ol>`;
    el.querySelectorAll('[data-up]').forEach((b) => b.addEventListener('click', () => move(Number(b.dataset.up), -1)));
    el.querySelectorAll('[data-down]').forEach((b) => b.addEventListener('click', () => move(Number(b.dataset.down), 1)));
    // trascinamento con puntatore (funziona anche col dito)
    el.querySelectorAll('.order-list li').forEach((li) => {
      li.addEventListener('pointerdown', (e) => {
        if (e.target.closest('button')) return;
        if (isTouch() && !e.target.closest('.handle')) return; // sul telefono si trascina dalla maniglia: il resto scorre la pagina
        e.preventDefault();
        const from = Number(li.dataset.pos);
        li.classList.add('dragging');
        li.setPointerCapture(e.pointerId);
        const onMove = (ev) => {
          const items = [...el.querySelectorAll('.order-list li')];
          const over = items.find((it) => {
            const r = it.getBoundingClientRect();
            return ev.clientY >= r.top && ev.clientY <= r.bottom;
          });
          if (over && over !== li) li.dataset.target = over.dataset.pos;
        };
        const onUp = () => {
          li.removeEventListener('pointermove', onMove);
          li.removeEventListener('pointerup', onUp);
          li.classList.remove('dragging');
          const to = li.dataset.target != null ? Number(li.dataset.target) : from;
          if (to !== from) {
            const [x] = order.splice(from, 1);
            order.splice(to, 0, x);
            sfx('click');
            commit();
          }
        };
        li.addEventListener('pointermove', onMove);
        li.addEventListener('pointerup', onUp);
      });
    });
  };
  const commit = () => {
    saveDraft([...order]);
    render();
  };
  const move = (pos, d) => {
    const to = pos + d;
    if (to < 0 || to >= order.length) return;
    [order[pos], order[to]] = [order[to], order[pos]];
    sfx('click');
    commit();
    el.querySelector(`[data-${d < 0 ? 'up' : 'down'}="${to}"]`)?.focus();
  };
  render();
  return {
    getCode: () => order.map((i) => lines[i]).join('\n'),
    reset: () => {
      order = shuffleLines(lines, seed);
      commit();
    },
    showSolution: () => {
      // Le righe della soluzione sono le stesse del modello, nell'ordine corretto.
      const sol = lesson.solution.split('\n').filter((l) => l.trim() !== '');
      const used = new Set();
      const o = sol.map((s) => lines.findIndex((l, i) => !used.has(i) && l === s && used.add(i)));
      if (o.every((i) => i >= 0) && o.length === lines.length) {
        order = o;
        commit();
      }
    },
    focus: () => el.querySelector('button')?.focus(),
  };
}

// "Prevedi il risultato" per SQL: una griglia modificabile al posto del testo libero.
async function makeTablePredict(el, lesson, draft, saveDraft, lang) {
  let grid = { columns: ['', ''], rows: [['', ''], ['', '']] };
  try {
    const d = typeof draft === 'string' && draft.startsWith('{') ? JSON.parse(draft) : null;
    if (d && Array.isArray(d.columns) && Array.isArray(d.rows)) grid = d;
  } catch {
    /* bozza illeggibile: si riparte dalla griglia vuota */
  }
  el.innerHTML = `<div class="predict">
    <pre class="code-block"><code>${await highlightToHTML(lesson.code, lang)}</code></pre>
    <p class="pixel" style="font-size:10px;color:var(--accent)">Quale tabella restituisce la query?</p>
    <p class="muted" style="margin:4px 0 8px;font-size:13px">Scrivi nella prima riga i <b>nomi delle colonne</b> e sotto i valori. Maiuscole, spazi e formato dei numeri non contano; NULL si può lasciare vuoto.${queryIsOrdered(lesson.code) ? ' La query ha un <b>ORDER BY</b>: l\'ordine delle righe conta.' : ' Senza ORDER BY l\'ordine delle righe non conta.'}</p>
    <div class="tbl-editor"></div>
    <div class="toolbar tbl-tools">
      <button type="button" class="btn small" data-t="addrow">+ Riga</button>
      <button type="button" class="btn small ghost" data-t="delrow">− Riga</button>
      <button type="button" class="btn small" data-t="addcol">+ Colonna</button>
      <button type="button" class="btn small ghost" data-t="delcol">− Colonna</button>
    </div>
    <div class="real"></div></div>`;
  const box = el.querySelector('.tbl-editor');
  let focusCell = null;
  const save = () => saveDraft(JSON.stringify(grid));
  const render = () => {
    const ncol = grid.columns.length;
    box.innerHTML = `<table class="tbl-grid"><thead><tr><th class="rn"></th>${grid.columns
      .map((c, j) => `<th><input aria-label="Nome della colonna ${j + 1}" data-r="-1" data-c="${j}" value="${esc(c)}" placeholder="colonna ${j + 1}"></th>`)
      .join('')}</tr></thead><tbody>${grid.rows
      .map((r, i) => `<tr><td class="rn">${i + 1}</td>${Array.from({ length: ncol }, (_, j) => `<td><input aria-label="Riga ${i + 1}, colonna ${j + 1}" data-r="${i}" data-c="${j}" value="${esc(r[j] ?? '')}"></td>`).join('')}</tr>`)
      .join('')}</tbody></table>`;
    box.querySelectorAll('input').forEach((inp) => {
      inp.setAttribute('autocapitalize', 'off');
      inp.setAttribute('autocomplete', 'off');
      inp.setAttribute('spellcheck', 'false');
      inp.addEventListener('focus', () => (focusCell = inp));
      inp.addEventListener('input', () => {
        const r = Number(inp.dataset.r);
        const c = Number(inp.dataset.c);
        if (r < 0) grid.columns[c] = inp.value;
        else grid.rows[r][c] = inp.value;
        save();
      });
      inp.addEventListener('keydown', (e) => {
        // Invio sull'ultima riga ne aggiunge una nuova
        if (e.key === 'Enter') {
          e.preventDefault();
          const r = Number(inp.dataset.r);
          if (r === grid.rows.length - 1) {
            grid.rows.push(Array(grid.columns.length).fill(''));
            save();
            render();
          }
          box.querySelector(`input[data-r="${r + 1}"][data-c="${inp.dataset.c}"]`)?.focus();
        }
      });
    });
  };
  render();
  el.querySelector('.tbl-tools').addEventListener('click', (e) => {
    const t = e.target.closest('[data-t]')?.dataset.t;
    if (!t) return;
    if (t === 'addrow') grid.rows.push(Array(grid.columns.length).fill(''));
    if (t === 'delrow' && grid.rows.length > 1) grid.rows.pop();
    if (t === 'addcol') {
      grid.columns.push('');
      grid.rows.forEach((r) => r.push(''));
    }
    if (t === 'delcol' && grid.columns.length > 1) {
      grid.columns.pop();
      grid.rows.forEach((r) => r.pop());
    }
    save();
    render();
  });
  return {
    isTable: true,
    getCode: () => lesson.code,
    getTable: () => grid,
    getPrediction: () => (grid.columns.concat(...grid.rows).some((x) => String(x).trim()) ? gridToText(grid) : ''),
    reveal: (out) => (el.querySelector('.real').innerHTML = `<p class="pixel" style="font-size:10px;margin-top:12px">Risultato reale:</p><pre class="code-block output">${esc(out)}</pre>`),
    reset: () => {
      grid = { columns: ['', ''], rows: [['', ''], ['', '']] };
      save();
      render();
    },
    focus: () => (focusCell || box.querySelector('input'))?.focus(),
    insert: (t) => {
      const inp = focusCell;
      if (!inp) return;
      const s = inp.selectionStart ?? inp.value.length;
      inp.value = inp.value.slice(0, s) + t + inp.value.slice(inp.selectionEnd ?? s);
      inp.dispatchEvent(new Event('input'));
    },
  };
}

async function makePredict(el, lesson, draft, saveDraft, lang) {
  el.innerHTML = `<div class="predict">
    <pre class="code-block"><code>${await highlightToHTML(lesson.code, lang)}</code></pre>
    <label for="pred" class="pixel" style="font-size:10px;color:var(--accent)">Cosa stampa questo programma?</label>
    <textarea id="pred" spellcheck="false" autocapitalize="off" autocorrect="off" autocomplete="off" placeholder="Scrivi qui l'output, riga per riga"></textarea>
    <div class="real"></div></div>`;
  const ta = el.querySelector('textarea');
  ta.value = typeof draft === 'string' ? draft : '';
  ta.addEventListener('input', () => saveDraft(ta.value));
  const w = {
    getCode: () => lesson.code,
    getPrediction: () => ta.value,
    reveal: (out) => (el.querySelector('.real').innerHTML = `<p class="pixel" style="font-size:10px;margin-top:12px">Output reale:</p><pre class="code-block output">${esc(out)}</pre>`),
    reset: () => (ta.value = ''),
    focus: () => ta.focus(),
    insert: (t) => {
      const s = ta.selectionStart;
      ta.value = ta.value.slice(0, s) + t + ta.value.slice(ta.selectionEnd);
      ta.selectionStart = ta.selectionEnd = s + t.length;
      saveDraft(ta.value);
    },
  };
  return w;
}
