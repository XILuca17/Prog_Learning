---
title: "Titoli: h1 e h2"
type: code
xp: 25
---

# Spiegazione
Una pagina HTML è fatta di **tag**: parole tra `< >` che racchiudono il contenuto, con un'apertura e una chiusura con la barra:

```html
<h1>Titolo principale</h1>
<h2>Sottotitolo</h2>
```

Ci sono sei livelli di titolo, da `<h1>` (il più importante) a `<h6>`. Di solito c'è **un solo** `<h1>` per pagina.

# Esempio
```html
<h1>Il mio diario di gioco</h1>
<h2>Livello 1</h2>
```

# Esercizio
Scrivi un titolo principale `PixelCode` e sotto un sottotitolo `Impara a programmare`.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
check("titolo h1", text("h1") === "PixelCode", "serve <h1>PixelCode</h1>");
check("sottotitolo h2", text("h2") === "Impara a programmare", "serve <h2>Impara a programmare</h2>");
```

# Suggerimenti
1. Il titolo: `<h1>PixelCode</h1>`.
2. Il sottotitolo usa `<h2>`.

# Soluzione
```html
<h1>PixelCode</h1>
<h2>Impara a programmare</h2>
```
