---
title: Struttura della pagina
type: order
xp: 25
---

# Spiegazione
Una pagina completa ha una struttura precisa:

```html
<!DOCTYPE html>
<html lang="it">
  <head> ... informazioni sulla pagina ... </head>
  <body> ... contenuto visibile ... </body>
</html>
```

Nel `<body>` si usano tag **semantici**, che dicono a cosa serve ogni parte:

- `<header>` intestazione, `<nav>` menu di navigazione
- `<main>` contenuto principale, `<section>` una sezione
- `<footer>` piè di pagina

Servono ai motori di ricerca e alle persone che usano lettori di schermo.

# Esempio
```html
<header><h1>Sito</h1></header>
<main><p>Contenuto</p></main>
<footer>© 2026</footer>
```

# Esercizio
Riordina le righe per ottenere una pagina valida: `head` con il titolo, poi `body` con `header`, `main` e `footer` in quest'ordine.

# Codice
```html
<!DOCTYPE html>
<html lang="it">
  <head>
    <title>Gilda dei programmatori</title>
  </head>
  <body>
    <header><h1>Gilda</h1></header>
    <main><p>Benvenuti, avventurieri!</p></main>
    <footer>Fondata nel 2026</footer>
  </body>
</html>
```

# Test
```javascript
check("titolo della pagina", document.title === "Gilda dei programmatori", "il <title> deve stare dentro <head>");
const figli = Array.prototype.map.call(document.body.children, (e) => e.tagName.toLowerCase()).filter((t) => t !== "script");
check("ordine del body", figli.join(",") === "header,main,footer", "nel body servono header, main e footer in quest'ordine (trovati: " + figli.join(",") + ")");
check("h1 nell'header", el("header > h1") !== null, "l'h1 deve stare dentro header");
check("paragrafo nel main", text("main > p") === "Benvenuti, avventurieri!", "il paragrafo deve stare dentro main");
```

# Suggerimenti
1. `<!DOCTYPE html>` è sempre la prima riga, `</html>` l'ultima.
2. Dentro `<html>` viene prima `<head>` (con il `<title>`) e poi `<body>`.
3. Usa i rientri come guida: le righe con più spazi stanno dentro quelle con meno spazi.

# Soluzione
```html
<!DOCTYPE html>
<html lang="it">
  <head>
    <title>Gilda dei programmatori</title>
  </head>
  <body>
    <header><h1>Gilda</h1></header>
    <main><p>Benvenuti, avventurieri!</p></main>
    <footer>Fondata nel 2026</footer>
  </body>
</html>
```
