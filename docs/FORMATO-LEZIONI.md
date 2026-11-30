# Formato delle lezioni

Le lezioni sono file Markdown in `content/<mondo>/`, separati dal codice dell'app.

## Mondo

`content/index.json` elenca i mondi in ordine. Ogni mondo ha un `world.json`:

```json
{
  "name": "Python",
  "badge": "PY",
  "color": "#3166d6",
  "runtime": "python",
  "editor": "python",
  "indent": "    ",
  "description": "Testo Markdown mostrato sulla mappa",
  "levels": ["01-ciao.md", "02-variabili.md"],
  "boss": "boss.md"
}
```

- `runtime`: chiave di `src/runtimes/registry.js` (browser) o di `runner/languages.mjs` (locale).
- `editor`: linguaggio per l'evidenziazione (vedi `src/editor/editor.js`).

## Livello

```markdown
---
title: Titolo del livello
type: code          # code | fill | bug | order | predict | boss
xp: 20
timeout: 8000       # facoltativo, ms
---

# Spiegazione
Testo breve (Markdown: **grassetto**, `codice`, elenchi, blocchi di codice, > consiglio).

# Esempio
```python
codice di esempio
```

# Esercizio
Cosa deve fare chi gioca.

# Dati
(solo SQL) istruzioni eseguite prima del codice: tabelle e righe.

# Codice
```python
codice iniziale / modello con ___ / righe da riordinare / programma da prevedere
```

# Test
```python
eq("nome del test", funzione(2), 4)
check("altro test", condizione, "messaggio se fallisce")
```

# Output atteso
```
output esatto del programma (in alternativa o in aggiunta ai test)
```

# Suggerimenti
1. primo suggerimento (si rivelano uno alla volta)
2. secondo

# Soluzione
```python
soluzione completa
```
```

### Tipi di esercizio

| Tipo | `# Codice` contiene | Verifica |
|---|---|---|
| `code`, `boss` | codice iniziale | test / output atteso |
| `bug` | codice con errori | test / output atteso |
| `fill` | modello con spazi `___` | il codice completato viene eseguito con i test |
| `order` | le righe **nell'ordine giusto** (l'app le mescola) | le righe nell'ordine scelto vengono eseguite con i test |
| `predict` | il programma da leggere | il programma viene eseguito e l'output reale confrontato con la previsione; la `# Soluzione` è l'output (controllata da `npm run validate`) |

### Helper dei test per linguaggio

I test sono scritti nel linguaggio del mondo e stampano righe `##TEST|OK|nome|` /
`##TEST|FAIL|nome|messaggio`. Helper disponibili:

| Linguaggio | Helper | Output del programma |
|---|---|---|
| Python, JS, TS, Ruby, PHP, Go | `check(nome, cond[, msg])`, `eq(nome, ottenuto, atteso)` | variabile `OUTPUT` |
| Java, C#, Kotlin | `check`, `eq` (eseguono anche il `main` dell'utente) | `OUTPUT` |
| C | `check(nome, cond, msg)`, `eq_int`, `eq_str`, `eq_double` | — |
| C++ | `check(nome, cond)`, `eq(nome, a, b)` | — |
| Swift, Rust | `check`, `eq` | — |
| Bash | `eq nome "$(cmd)" atteso`, `check nome comando args…` | `$OUTPUT` |
| HTML/CSS | JavaScript nella pagina: `check`, `el(sel)`, `all(sel)`, `css(sel, prop)`, `text(sel)` | — |
| SQL | blocchi `-- nome` seguiti da una query che restituisce 1; tabella `risultato` = ultima SELECT | — |

Dopo ogni modifica esegui `npm run validate -- --worlds <mondo>`.

## Aggiungere un linguaggio

1. Crea `content/<id>/` e aggiungi `<id>` a `content/index.json`.
2. Runtime nel browser: aggiungi un worker in `src/runtimes/workers/` e una voce in
   `RUNTIMES` (`src/runtimes/registry.js`). Runtime locale: aggiungi una voce in
   `runner/languages.mjs` (rilevamento, file, comandi) e in `RUNTIMES` con `where: 'local'`.
3. Facoltativo: regole di spiegazione degli errori in `src/engine/errors.js`.
