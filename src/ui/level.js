// Schermata di un livello: lezione, esercizio, esecuzione, verifica, ricompense.
import { getSave, update } from '../game/store.js';
import {
  completeLevel, loseHeart, scheduleMistake, reviewSuccess, gainHeart, checkBadges, msToNextHeart, playerLevel,
} from '../game/rules.js';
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

// Una cassa del bottino: chiusa finché non la tocchi, poi mostra rarità, punti e oggetto.
function chestHTML(c, i) {
  const r = RARITY[c.rarity];
  const loot = c.item ? `${esc(SHOP_CATEGORIES[c.item.slot] || '')}: <b>${esc(c.item.name)}</b><br>` : '';
  return `<button type="button" class="chest" data-rarity="${r.id}" style="--rar:${r.color};animation-delay:${i * 0.12}s" aria-label="Cassa ${i + 1}: tocca per aprirla">
    <img class="px chest-closed" src="${chestURL(r.color)}" alt="">
    <img class="px chest-open" src="${chestURL(r.color, true)}" alt="">
    <span class="chest-loot"><span class="rar-name" style="color:${r.color}">${esc(r.name)}</span>${loot}+${c.points} punti</span>
  </button>`;
}

const KEYS_BAR = ['(', ')', '{', '}', '[', ']', ':', ';', '"', "'", '=', '<', '>', '+', '-', '*', '/', '_', '.', ',', '#', '$', '&', '|', '!', '⇥'];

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
  if (!review && !alreadyDone && save.hearts.count <= 0) {
    const mins = Math.ceil(msToNextHeart(save) / 60000);
    main.innerHTML = `<div class="panel"><h1>${sprite('heartEmpty', { size: 22 })} Niente cuori!</h1>
      <p>Hai finito i cuori. Puoi recuperarli in due modi:</p>
      <ul><li>fai un <b>ripasso</b> (ogni ripasso riuscito ridà un cuore), oppure</li><li>aspetta: il prossimo cuore arriva tra circa <b>${mins} minuti</b>.</li></ul>
      <p class="muted">I livelli già completati si possono rigiocare anche senza cuori.</p>
      <div class="toolbar"><a class="btn blue" href="#/ripasso">Vai al ripasso</a><a class="btn ghost" href="#/mondo/${world.id}">Mappa</a></div></div>`;
    return;
  }

  const phases = lesson.phases || [];
  const isPhased = phases.length > 0;
  const state = {
    attempts: 0, fails: 0, hintsUsed: 0, hintsTotal: 0, solutionSeen: false, running: false, widget: null, lastVerdict: null,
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
    </div>
    <div class="level-grid" data-tab="lesson">
      <section class="lesson-panel panel lesson" aria-label="Lezione"></section>
      <section class="work" aria-label="Esercizio">
        <div class="task-mobile"></div>
        <div class="widget"></div>
        <div class="keys" aria-label="Simboli rapidi"></div>
        <div class="toolbar">
          ${isPredict ? '' : `<button class="btn blue" data-act="run" title="Esegui (Ctrl+Invio)">${sprite('play', { size: 12 })} Esegui</button>`}
          <button class="btn green" data-act="check" title="Verifica (Ctrl+Shift+Invio)">${sprite('check', { size: 14 })} Verifica</button>
          <button class="btn" data-act="hint">${sprite('bulb', { size: 12 })} Suggerimento</button>
          <span class="spacer"></span>
          ${isPredict ? '' : `<button class="btn small ghost" data-act="reset" title="Ripristina il codice iniziale">↺ Ripristina</button>`}
        </div>
        ${isTouch() ? '' : '<p class="shortcuts">Scorciatoie: <kbd>Ctrl/⌘</kbd>+<kbd>Invio</kbd> esegue · <kbd>Ctrl/⌘</kbd>+<kbd>Shift</kbd>+<kbd>Invio</kbd> verifica</p>'}
        <div class="status-line" aria-live="polite"></div>
        ${isHtml ? '<iframe class="preview" title="Anteprima della pagina" sandbox="allow-scripts"></iframe>' : ''}
        <div class="console" aria-live="polite">
          <div class="head">${sprite('play', { size: 10 })} Console</div>
          <div class="body"><p class="muted">Premi <b>Esegui</b> per provare il codice, <b>Verifica</b> per i test.</p></div>
        </div>
        <div class="hints" aria-live="polite"></div>
      </section>
    </div>`;

  const $ = (sel) => main.querySelector(sel);
  const grid = $('.level-grid');
  const consoleBody = $('.console .body');
  const status = $('.status-line');
  const setStatus = (t) => (status.textContent = t || '');

  // Schede (telefono)
  main.querySelectorAll('.tabs button').forEach((b) =>
    b.addEventListener('click', () => {
      grid.dataset.tab = b.dataset.tab;
      main.querySelectorAll('.tabs button').forEach((x) => x.setAttribute('aria-selected', String(x === b)));
      if (b.dataset.tab === 'code') state.widget?.focus?.();
    }),
  );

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

  // ----- Palco animato -----
  const bossLives = isPhased ? phases.length : 0;
  const power = lesson.isBoss ? sectionPower(save, world, lesson.section) : 0;
  const stage = createStage(main.querySelector('.stage-slot'), { world, lesson, bossLives, bossLivesLeft: bossLives - state.phase, power });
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
  const saveDraft = (v) => update((s) => (s.drafts[draftKey] = v));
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
      destroy: () => ed.destroy(),
    };
    if (isHtml) refreshPreview(ed.value);
  }

  // Barra simboli per il telefono
  if (state.widget.insert) {
    const kb = $('.keys');
    kb.innerHTML = KEYS_BAR.map((k) => `<button type="button" aria-label="Inserisci ${k === '⇥' ? 'tabulazione' : k}">${esc(k)}</button>`).join('');
    kb.querySelectorAll('button').forEach((b, i) =>
      b.addEventListener('mousedown', (e) => {
        e.preventDefault();
        const k = KEYS_BAR[i];
        state.widget.insert(k === '⇥' ? world.indent || '    ' : k);
      }),
    );
  }

  // ----- Console -----
  const showResult = (verdict, { mode }) => {
    const out = [];
    const fail = !verdict.passed && mode === 'test';
    const problem = verdict.compileError || verdict.error || verdict.timedOut || verdict.memoryExceeded;
    if (problem) {
      const d = describeFailure(rtId, verdict);
      out.push(`<div class="explain"><h4>${esc(d.title)}</h4><p>${esc(d.body)}</p>${d.technical ? `<details><summary>Messaggio tecnico</summary><pre>${esc(d.technical)}</pre></details>` : ''}</div>`);
      state.widget.setErrorLine?.(d.line || null);
    } else state.widget.setErrorLine?.(null);
    if (mode === 'test' && verdict.tests.length) {
      out.push(
        `<ul class="tests">${verdict.tests
          .map((t) => `<li><span class="${t.ok ? 'ok' : 'ko'}">${t.ok ? '✔' : '✘'}</span><div>${esc(t.name)}${t.ok ? '' : `<pre>${esc(t.message)}</pre>`}</div></li>`)
          .join('')}</ul>`,
      );
    }
    if (mode === 'test' && verdict.passed) out.unshift(`<div class="explain good"><h4>Tutti i test superati!</h4></div>`);
    else if (fail && !problem) {
      const d = describeFailure(rtId, verdict);
      out.unshift(`<div class="explain"><h4>${esc(d.title)}</h4><p>${esc(d.body)}</p></div>`);
    }
    if (verdict.stdout) out.push(`<pre class="stdout">${esc(verdict.stdout)}</pre>`);
    if (verdict.stderr && !verdict.compileError) out.push(`<pre class="stderr">${esc(verdict.stderr)}</pre>`);
    if (!verdict.stdout && !problem && mode === 'run' && !isHtml) out.push('<p class="muted">(il programma non ha stampato nulla)</p>');
    if (isHtml && mode === 'run') out.push('<p class="muted">Guarda l\'anteprima qui sopra.</p>');
    out.push(`<p class="muted" style="font-size:12px">${verdict.durationMs ? `${verdict.durationMs} ms` : ''}</p>`);
    consoleBody.innerHTML = out.join('');
    if (isPhone()) main.querySelector('.console')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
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
    const res = await runCode('run');
    if (!res) return;
    const v = evaluate({ expectedOutput: null }, res, 'run');
    showResult(v, { mode: 'run' });
  };

  const onCheck = async () => {
    if (!review && !alreadyDone && getSave().hearts.count <= 0) {
      toast('Niente cuori! Fai un ripasso o aspetta qualche minuto.', { icon: 'heartEmpty' });
      return;
    }
    let verdict;
    if (isPredict) {
      const prediction = state.widget.getPrediction();
      if (!prediction.trim()) {
        toast('Scrivi prima cosa pensi che stampi il programma.', { icon: 'eye' });
        return;
      }
      const res = await runCode('run');
      if (!res) return;
      verdict = evaluate({ expectedOutput: null }, res, 'run');
      const problem = verdict.compileError || verdict.error || verdict.timedOut;
      const ok = !problem && comparePrediction(prediction, verdict.stdout);
      verdict.tests = [{ name: 'La tua previsione coincide con l\'output reale', ok, message: ok ? '' : 'L\'output reale è diverso. Rileggi il codice riga per riga.' }];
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
    if (verdict.passed && isPhased && state.phase < phases.length - 1) return phaseCleared(verdict);
    if (verdict.passed) return win(verdict);
    // sconfitta
    sfx('fail');
    state.fails += 1;
    stage.hurt();
    showResult(verdict, { mode: 'test' });
    main.querySelector('.work').classList.add('shake');
    setTimeout(() => main.querySelector('.work')?.classList.remove('shake'), 500);
    const runnerMissing = verdict.error?.kind === 'runner' || verdict.error?.kind === 'runtime';
    if (runnerMissing) return;
    update((s) => {
      s.stats.fails += 1;
      if (!review && !alreadyDone) {
        const left = loseHeart(s);
        setTimeout(() => {
          sfx('hurt');
          toast(left > 0 ? `Hai perso un cuore. Ne restano ${left}.` : 'Hai finito i cuori! Il ripasso te ne ridà.', { icon: 'heartEmpty' });
        }, 300);
      }
      scheduleMistake(s, key);
    });
    if (state.attempts === 2 && state.hintsUsed === 0 && currentHints().length) toast('Bloccato? Prova un <b>suggerimento</b>!', { icon: 'bulb' });
  };

  const phaseCleared = async (verdict) => {
    showResult(verdict, { mode: 'test' });
    const left = await stage.hit(`-1 ♥  (potenza ${power})`);
    state.phase += 1;
    if (!alreadyDone && !review) update((s) => ((s.bossProgress = s.bossProgress || {})[key] = state.phase));
    state.hintsTotal += state.hintsUsed;
    state.hintsUsed = 0;
    await renderPhases();
    await renderHints();
    toast(`Colpito! Al boss restano <b>${left}</b> vite. Nuovo obiettivo sbloccato.`, { icon: 'sword' });
    main.querySelector('.task-mobile')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };

  const win = async (verdict) => {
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
      rewards = completeLevel(s, { key, type: lesson.type, baseXp: lesson.xp, attempts: state.fails + 1, hintsUsed: state.hintsTotal + state.hintsUsed, solutionSeen: state.solutionSeen, isReview: review });
      if (review || s.review[key]) {
        if (review) {
          reviewOutcome = reviewSuccess(s, key);
          s.stats.reviewsDone = (s.stats.reviewsDone || 0) + 1;
          gainHeart(s, 1);
        }
      }
      levelUp = playerLevel(s.xp) > before;
      delete s.drafts[key];
    });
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
         ${review ? `<span>${sprite('heart', { size: 18 })} +1</span>` : ''}
         ${rewards.streak.extended ? `<span>${sprite('flame', { size: 18 })} ${rewards.streak.current}</span>` : ''}
       </div>
       ${reviewOutcome === 'mastered' ? '<p>Argomento padroneggiato: esce dal ripasso!</p>' : ''}
       ${levelUp ? `<p class="pixel" style="color:var(--accent);font-size:11px">LEVEL UP! Ora sei LV ${playerLevel(getSave().xp)}</p>` : ''}
       ${state.solutionSeen ? '<p class="muted">Hai guardato la soluzione: ricompensa ridotta. Riprova più avanti per le 3 stelle!</p>' : ''}
       ${rewards.chests.length ? `<h3 class="pixel chest-title">Bottino del boss: apri le casse!</h3><div class="chests">${rewards.chests.map((c, i) => chestHTML(c, i)).join('')}</div>` : ''}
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
    if (state.hintsUsed < currentHints().length) {
      state.hintsUsed++;
      sfx('hint');
    } else if (!state.solutionSeen) {
      const ok = await confirmBox('Vuoi vedere la soluzione? Il livello darà meno ricompense (1 stella, niente monete).', { ok: 'Mostra', cancel: 'Ci provo ancora' });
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
