---
title: "Boss: il portale del regno"
type: boss
xp: 120
---

# Spiegazione
Costruisci la struttura di un sito vero, fase dopo fase.

# Esempio
```html
<!-- scrivi qui -->
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```html
<!-- scrivi qui -->
```

# Fase 1
Crea un `<header>` con un `<h1>` e un `<nav>` con almeno 3 link.

# Test 1
```javascript
check("h1", el("header h1") !== null, "un <h1> nell'header");
check("menu", all("header nav a").length >= 3, "almeno 3 link in un <nav> dentro l'header");
```

# Suggerimenti 1
1. Il `<nav>` va dentro l'`<header>`.
2. Puoi usare `<ul>` e `<li>` per i link.

# Fase 2
Aggiungi un `<main>` con una `<section id="notizie">` che contiene almeno 2 `<article>` con un `<h3>` ciascuno.

# Test 2
```javascript
check("section", el("main section#notizie") !== null, "una <section id=\"notizie\"> dentro <main>");
check("articoli", all("#notizie article h3").length >= 2, "almeno 2 article con <h3>");
```

# Suggerimenti 2
1. `<main><section id="notizie">...</section></main>`
2. Ogni `<article>` con il suo `<h3>`.

# Fase 3
Aggiungi un `<footer>` con un `<button type="button">` di testo `Torna su` e un `<span class="anno">` con l'anno.

# Test 3
```javascript
check("pulsante", el("footer button[type=button]") && text("footer button") === "Torna su", "un button Torna su nel footer");
check("anno", /^\d{4}$/.test(text("footer span.anno") || ""), "uno <span class=\"anno\"> con un anno di 4 cifre");
```

# Suggerimenti 3
1. `<footer><button type="button">Torna su</button></footer>`
2. `<span class="anno">2026</span>`

# Suggerimenti
1. Il `<nav>` va dentro l'`<header>`.
2. Puoi usare `<ul>` e `<li>` per i link.

# Soluzione
```html
<header>
  <h1>Regno di Bit</h1>
  <nav>
    <ul>
      <li><a href="#notizie">Notizie</a></li>
      <li><a href="#eroi">Eroi</a></li>
      <li><a href="#mappa">Mappa</a></li>
    </ul>
  </nav>
</header>

<main>
  <section id="notizie">
    <h2>Notizie</h2>
    <article>
      <h3>Nuovo ponte</h3>
      <p>Costruito sul fiume dei dati.</p>
    </article>
    <article>
      <h3>Festa al castello</h3>
      <p>Sabato si balla.</p>
    </article>
  </section>
</main>

<footer>
  <p>Regno di Bit, <span class="anno">2026</span></p>
  <button type="button">Torna su</button>
</footer>
```
