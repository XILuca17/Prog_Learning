---
title: "Boss: la pagina del cavaliere"
type: boss
xp: 120
---

# Spiegazione
Il primo boss vuole una pagina completa. Aggiungi un pezzo per fase, sotto quello che hai già scritto.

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
Scrivi il titolo `Sir Pixel` (h1) e un paragrafo che contenga la parola `coraggioso` in `<strong>`.

# Test 1
```javascript
check("titolo", text("h1") === "Sir Pixel", "serve <h1>Sir Pixel</h1>");
check("strong", text("p strong") === "coraggioso", "serve <strong>coraggioso</strong> dentro un paragrafo");
```

# Suggerimenti 1
1. `<h1>Sir Pixel</h1>`
2. `<p>Un cavaliere <strong>coraggioso</strong>.</p>`

# Fase 2
Aggiungi un `<h2>Imprese</h2>` e un elenco **numerato** con almeno 3 imprese.

# Test 2
```javascript
check("h2", text("h2") === "Imprese", "serve <h2>Imprese</h2>");
check("imprese", all("ol > li").length >= 3, "servono almeno 3 <li> in un <ol>");
```

# Suggerimenti 2
1. `<ol>` con tre `<li>`.
2. Il testo delle imprese è libero.

# Fase 3
Aggiungi un'immagine `cavaliere.png` con un `alt` di almeno 10 caratteri e un link `Contatti` che porta a `#contatti`.

# Test 3
```javascript
const i = el("img");
check("immagine", i && i.getAttribute("src") === "cavaliere.png" && (i.getAttribute("alt") || "").length >= 10, "img con src cavaliere.png e alt descrittivo");
const a = [...document.querySelectorAll("a")].find((x) => x.textContent.trim() === "Contatti");
check("link", a && a.getAttribute("href") === "#contatti", "un link Contatti con href=\"#contatti\"");
```

# Suggerimenti 3
1. `<img src="cavaliere.png" alt="...">`
2. `<a href="#contatti">Contatti</a>`

# Suggerimenti
1. `<h1>Sir Pixel</h1>`
2. `<p>Un cavaliere <strong>coraggioso</strong>.</p>`

# Soluzione
```html
<h1>Sir Pixel</h1>
<p>Un cavaliere <strong>coraggioso</strong> del regno di Bit.</p>

<h2>Imprese</h2>
<ol>
  <li>Ha sconfitto il drago del bug</li>
  <li>Ha attraversato il ponte fragile</li>
  <li>Ha salvato il castello</li>
</ol>

<img src="cavaliere.png" alt="Il cavaliere Sir Pixel in armatura">
<a href="#contatti">Contatti</a>
```
