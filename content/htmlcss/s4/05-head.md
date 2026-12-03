---
title: "La pagina completa: head e lang"
type: code
xp: 25
---

# Spiegazione
Una pagina vera ha una struttura completa:

```html
<!doctype html>
<html lang="it">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Titolo nella scheda</title>
  </head>
  <body>
    ...contenuto visibile...
  </body>
</html>
```

`lang="it"` dice la lingua (per la pronuncia dei lettori di schermo), `viewport` fa funzionare bene la pagina sui telefoni.

# Esempio
```html
<!doctype html>
<html lang="it">
  <head>
    <meta charset="utf-8">
    <title>Diario</title>
  </head>
  <body>
    <h1>Diario</h1>
  </body>
</html>
```

# Esercizio
Scrivi una pagina completa in italiano con titolo (nella scheda) `Bottega di Bit`, il meta `viewport` e nel body un `<h1>Bottega di Bit</h1>`.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
check("lingua", document.documentElement.lang === "it", "<html lang=\"it\">");
check("titolo scheda", document.title === "Bottega di Bit", "<title>Bottega di Bit</title>");
const v = el("meta[name=viewport]");
check("viewport", v && /width=device-width/.test(v.getAttribute("content")), "meta viewport con width=device-width");
check("h1", text("body h1") === "Bottega di Bit", "un <h1> nel body");
```

# Suggerimenti
1. Parti da `<!doctype html>` e `<html lang="it">`.
2. Nel `<head>`: charset, viewport e title.

# Soluzione
```html
<!doctype html>
<html lang="it">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Bottega di Bit</title>
  </head>
  <body>
    <h1>Bottega di Bit</h1>
  </body>
</html>
```
