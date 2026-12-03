---
title: "header, main e footer"
type: code
xp: 25
---

# Spiegazione
L'HTML moderno ha tag che descrivono le **parti** di una pagina (tag *semantici*): aiutano i motori di ricerca e chi usa un lettore di schermo.

```html
<header>Logo e titolo</header>
<main>Il contenuto principale</main>
<footer>© 2026 PixelCode</footer>
```

# Esempio
```html
<header>
  <h1>Gazzetta del Regno</h1>
</header>
<main>
  <p>Notizie del giorno.</p>
</main>
<footer>
  <p>Redazione di Bit</p>
</footer>
```

# Esercizio
Struttura la pagina con un `<header>` che contiene un `<h1>`, un `<main>` con almeno un paragrafo e un `<footer>`.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
check("header con h1", el("header h1") !== null, "serve un <h1> dentro <header>");
check("main con paragrafo", el("main p") !== null, "serve un <p> dentro <main>");
check("footer", el("footer") !== null, "serve un <footer>");
check("un solo main", all("main").length === 1, "ci deve essere un solo <main>");
```

# Suggerimenti
1. Tre blocchi: `<header>`, `<main>`, `<footer>`.
2. Il titolo va dentro l'header.

# Soluzione
```html
<header>
  <h1>Il mio sito</h1>
</header>
<main>
  <p>Benvenuto nel mio sito.</p>
</main>
<footer>
  <p>Fatto con PixelCode</p>
</footer>
```
