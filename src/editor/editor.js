// Editor di codice (CodeMirror 6) con tema pixel e linguaggi caricati su richiesta.
import { EditorState, Compartment } from '@codemirror/state';
import {
  EditorView, keymap, lineNumbers, highlightActiveLine, highlightActiveLineGutter,
  drawSelection, Decoration, ViewPlugin, placeholder as cmPlaceholder,
} from '@codemirror/view';
import { defaultKeymap, history, historyKeymap, indentWithTab, undo, redo, cursorCharLeft, cursorCharRight, indentMore } from '@codemirror/commands';
import {
  bracketMatching, indentOnInput, syntaxHighlighting, HighlightStyle, StreamLanguage, indentUnit,
} from '@codemirror/language';
import { closeBrackets, closeBracketsKeymap } from '@codemirror/autocomplete';
import { tags as t } from '@lezer/highlight';
import { isPhone } from '../ui/device.js';
import { highlightTree } from '@lezer/highlight';

export const pixelHighlight = HighlightStyle.define([
  { tag: [t.keyword, t.controlKeyword, t.moduleKeyword, t.operatorKeyword, t.definitionKeyword], color: 'var(--syn-kw)', fontWeight: '700' },
  { tag: [t.string, t.special(t.string), t.regexp, t.character], color: 'var(--syn-str)' },
  { tag: [t.number, t.bool, t.null, t.atom], color: 'var(--syn-num)' },
  { tag: [t.comment, t.lineComment, t.blockComment], color: 'var(--syn-com)', fontStyle: 'italic' },
  { tag: [t.function(t.variableName), t.function(t.propertyName), t.definition(t.function(t.variableName))], color: 'var(--syn-fn)' },
  { tag: [t.typeName, t.className, t.namespace, t.standard(t.typeName)], color: 'var(--syn-type)' },
  { tag: [t.propertyName, t.attributeName], color: 'var(--syn-prop)' },
  { tag: [t.tagName, t.heading], color: 'var(--syn-tag)', fontWeight: '700' },
  { tag: [t.operator, t.punctuation, t.bracket], color: 'var(--syn-op)' },
  { tag: [t.meta, t.processingInstruction, t.annotation], color: 'var(--syn-meta)' },
  { tag: [t.variableName, t.self], color: 'var(--syn-var)' },
  { tag: t.invalid, color: 'var(--bad)' },
]);

const theme = EditorView.theme({
  '&': { backgroundColor: 'var(--code-bg)', color: 'var(--code-fg)', fontSize: 'var(--code-size)', height: '100%' },
  '.cm-content': { fontFamily: 'var(--font-mono)', caretColor: 'var(--accent)', padding: '8px 0' },
  '.cm-scroller': { fontFamily: 'var(--font-mono)', lineHeight: '1.55' },
  '.cm-gutters': { backgroundColor: 'var(--code-gutter)', color: 'var(--muted)', border: 'none', borderRight: '3px solid var(--line)' },
  '.cm-activeLine': { backgroundColor: 'var(--code-active)' },
  '.cm-activeLineGutter': { backgroundColor: 'var(--code-active)', color: 'var(--fg)' },
  '&.cm-focused .cm-cursor': { borderLeft: '3px solid var(--accent)' },
  '&.cm-focused': { outline: 'none' },
  '.cm-selectionBackground, &.cm-focused .cm-selectionBackground, ::selection': { backgroundColor: 'var(--code-sel) !important' },
  '.cm-matchingBracket': { backgroundColor: 'var(--code-sel)', outline: '1px solid var(--accent)' },
  '.cm-errorLine': { backgroundColor: 'var(--code-err)' },
  '.cm-placeholder': { color: 'var(--muted)' },
});

const legacy = (loader, name) => async () => StreamLanguage.define((await loader())[name]);

// Linguaggio dell'editor per ogni mondo (estendibile).
export const EDITOR_LANGS = {
  python: async () => (await import('@codemirror/lang-python')).python(),
  javascript: async () => (await import('@codemirror/lang-javascript')).javascript(),
  typescript: async () => (await import('@codemirror/lang-javascript')).javascript({ typescript: true }),
  html: async () => (await import('@codemirror/lang-html')).html(),
  css: async () => (await import('@codemirror/lang-css')).css(),
  sql: async () => (await import('@codemirror/lang-sql')).sql(),
  c: async () => (await import('@codemirror/lang-cpp')).cpp(),
  cpp: async () => (await import('@codemirror/lang-cpp')).cpp(),
  java: async () => (await import('@codemirror/lang-java')).java(),
  php: async () => (await import('@codemirror/lang-php')).php({ plain: false }),
  rust: async () => (await import('@codemirror/lang-rust')).rust(),
  go: async () => (await import('@codemirror/lang-go')).go(),
  ruby: legacy(() => import('@codemirror/legacy-modes/mode/ruby'), 'ruby'),
  swift: legacy(() => import('@codemirror/legacy-modes/mode/swift'), 'swift'),
  bash: legacy(() => import('@codemirror/legacy-modes/mode/shell'), 'shell'),
  csharp: legacy(() => import('@codemirror/legacy-modes/mode/clike'), 'csharp'),
  kotlin: legacy(() => import('@codemirror/legacy-modes/mode/clike'), 'kotlin'),
};
EDITOR_LANGS.cs = EDITOR_LANGS.csharp;
EDITOR_LANGS.js = EDITOR_LANGS.javascript;
EDITOR_LANGS.ts = EDITOR_LANGS.typescript;
EDITOR_LANGS.sh = EDITOR_LANGS.bash;
EDITOR_LANGS.shell = EDITOR_LANGS.bash;
EDITOR_LANGS.py = EDITOR_LANGS.python;
EDITOR_LANGS['c++'] = EDITOR_LANGS.cpp;
EDITOR_LANGS.rs = EDITOR_LANGS.rust;
EDITOR_LANGS.rb = EDITOR_LANGS.ruby;
EDITOR_LANGS.kt = EDITOR_LANGS.kotlin;

const langCache = new Map();
export async function loadLanguage(name) {
  const key = (name || '').toLowerCase();
  if (!EDITOR_LANGS[key]) return [];
  if (!langCache.has(key)) langCache.set(key, EDITOR_LANGS[key]());
  return langCache.get(key);
}

// Evidenzia una riga con errore.
const errorLineDeco = Decoration.line({ class: 'cm-errorLine' });
function errorLinePlugin(getLine) {
  return ViewPlugin.fromClass(
    class {
      constructor(view) {
        this.decorations = this.build(view);
      }
      update(u) {
        this.decorations = this.build(u.view);
      }
      build(view) {
        const n = getLine();
        if (!n || n < 1 || n > view.state.doc.lines) return Decoration.none;
        const line = view.state.doc.line(n);
        return Decoration.set([errorLineDeco.range(line.from)]);
      }
    },
    { decorations: (v) => v.decorations },
  );
}

export async function createEditor(parent, { doc = '', language, readOnly = false, onChange, placeholder = '', indent = '    ' } = {}) {
  const lang = await loadLanguage(language);
  let errorLine = null;
  const ro = new Compartment();
  const view = new EditorView({
    parent,
    state: EditorState.create({
      doc,
      extensions: [
        lineNumbers(),
        highlightActiveLineGutter(),
        history(),
        drawSelection(),
        indentOnInput(),
        indentUnit.of(indent),
        bracketMatching(),
        closeBrackets(),
        highlightActiveLine(),
        syntaxHighlighting(pixelHighlight),
        keymap.of([...closeBracketsKeymap, ...defaultKeymap, ...historyKeymap, indentWithTab]),
        theme,
        isPhone() ? EditorView.lineWrapping : [],
        lang,
        errorLinePlugin(() => errorLine),
        ro.of([EditorState.readOnly.of(readOnly), EditorView.editable.of(!readOnly)]),
        placeholder ? cmPlaceholder(placeholder) : [],
        EditorView.contentAttributes.of({ 'aria-label': 'Editor di codice', spellcheck: 'false', autocapitalize: 'off', autocorrect: 'off', autocomplete: 'off', enterkeyhint: 'enter' }),
        EditorView.updateListener.of((u) => {
          if (u.docChanged) {
            if (errorLine) {
              errorLine = null;
            }
            onChange?.(u.state.doc.toString());
          }
        }),
      ],
    }),
  });
  return {
    view,
    get value() {
      return view.state.doc.toString();
    },
    set value(v) {
      view.dispatch({ changes: { from: 0, to: view.state.doc.length, insert: v } });
    },
    setErrorLine(n) {
      errorLine = n;
      view.dispatch({});
      if (n && n <= view.state.doc.lines) {
        const pos = view.state.doc.line(n).from;
        view.dispatch({ effects: EditorView.scrollIntoView(pos, { y: 'center' }) });
      }
    },
    insert(text) {
      const { from, to } = view.state.selection.main;
      view.dispatch({ changes: { from, to, insert: text }, selection: { anchor: from + text.length } });
      view.focus();
    },
    /** Inserisce una coppia (parentesi, virgolette) con il cursore in mezzo, o intorno alla selezione. */
    insertPair(open, close) {
      const { from, to } = view.state.selection.main;
      const sel = view.state.sliceDoc(from, to);
      view.dispatch({ changes: { from, to, insert: open + sel + close }, selection: sel ? { anchor: from + 1, head: from + 1 + sel.length } : { anchor: from + open.length } });
      view.focus();
    },
    /** Comandi della barra del telefono: annulla, ripeti, frecce, rientro. */
    command(name) {
      const cmd = { undo, redo, left: cursorCharLeft, right: cursorCharRight, indent: indentMore }[name];
      if (cmd) cmd(view);
      view.focus();
    },
    focus() {
      view.focus();
    },
    destroy() {
      view.destroy();
    },
  };
}

function escapeHtml(s) {
  return s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
}

/** Evidenziazione statica (per esempi nelle lezioni). */
export async function highlightToHTML(code, language) {
  const support = await loadLanguage(language);
  const parser = support?.language?.parser;
  if (!parser) return escapeHtml(code);
  const tree = parser.parse(code);
  let html = '';
  let pos = 0;
  highlightTree(tree, pixelHighlight, (from, to, classes) => {
    if (from > pos) html += escapeHtml(code.slice(pos, from));
    html += `<span class="${classes}">${escapeHtml(code.slice(from, to))}</span>`;
    pos = to;
  });
  if (pos < code.length) html += escapeHtml(code.slice(pos));
  return html;
}

// gli stili dell'evidenziazione servono anche fuori dall'editor (esempi nelle lezioni)
import { StyleModule } from 'style-mod';
if (typeof document !== 'undefined') StyleModule.mount(document, pixelHighlight.module);
