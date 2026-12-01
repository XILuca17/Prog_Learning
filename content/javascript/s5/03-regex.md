---
title: Espressioni regolari
type: fill
xp: 30
---

# Spiegazione
In JavaScript le regex si scrivono tra barre: `/\d+/g`. Le lettere dopo la barra finale sono i **flag**: `g` (tutte le occorrenze), `i` (ignora maiuscole), `m` (multilinea).

| Metodo | Uso |
|---|---|
| `regex.test(s)` | `true`/`false` |
| `s.match(/x/g)` | array delle occorrenze (o `null`) |
| `s.matchAll(/(x)/g)` | iteratore con i gruppi |
| `s.replace(/x/g, "y")` | sostituzione (anche con una funzione) |

I **gruppi con nome** rendono il codice leggibile: `/(?<anno>\d{4})-(?<mese>\d{2})/` e poi `m.groups.anno`.

# Esempio
```javascript
const m = "2026-12-01".match(/(?<anno>\d{4})-(?<mese>\d{2})-(?<giorno>\d{2})/);
console.log(m.groups.giorno, m.groups.mese);   // 01 12
console.log("ciao mondo".replace(/o/g, "0"));  // cia0 m0nd0
```

# Esercizio
Completa le funzioni:

- `hashtag(testo)` → l'array degli hashtag (`#parola`), oppure `[]`
- `slug(titolo)` → minuscolo, con ogni sequenza di caratteri non alfanumerici sostituita da `-` e senza `-` all'inizio e alla fine
- `dataItaliana(iso)` → da `"2026-12-01"` a `"01/12/2026"`

# Codice
```javascript
const hashtag = (testo) => testo.match(/#\w+/___) ?? [];

const slug = (titolo) =>
  titolo.toLowerCase().replace(/[^a-z0-9]+/g, "___").replace(/^-|-$/g, "___");

function dataItaliana(iso) {
  const m = iso.match(/(?<anno>\d{4})-(?<mese>\d{2})-(?<giorno>\d{2})/);
  const { anno, mese, giorno } = m.___;
  return `${giorno}/${mese}/${anno}`;
}
```

# Test
```javascript
eq("hashtag", hashtag("Oggi #codice e #pixelart!"), ["#codice", "#pixelart"]);
eq("nessun hashtag", hashtag("niente"), []);
eq("slug", slug("  Ciao, Mondo! JS 2026 "), "ciao-mondo-js-2026");
eq("data", dataItaliana("2026-12-01"), "01/12/2026");
```

# Suggerimenti
1. Per trovare **tutte** le occorrenze serve il flag `g`.
2. Il separatore è il trattino `-`; all'inizio e alla fine va sostituito con la stringa vuota.
3. I gruppi con nome si trovano nella proprietà `groups`.

# Soluzione
```javascript
const hashtag = (testo) => testo.match(/#\w+/g) ?? [];

const slug = (titolo) =>
  titolo.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");

function dataItaliana(iso) {
  const m = iso.match(/(?<anno>\d{4})-(?<mese>\d{2})-(?<giorno>\d{2})/);
  const { anno, mese, giorno } = m.groups;
  return `${giorno}/${mese}/${anno}`;
}
```
