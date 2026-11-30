---
title: Liste e link
type: fill
xp: 20
---

# Spiegazione
Le **liste** si fanno con:

- `<ul>` (lista puntata) oppure `<ol>` (lista numerata)
- dentro, ogni voce è un `<li>`

I **link** usano il tag `<a>` con l'**attributo** `href`, che indica dove portare:

```html
<a href="https://example.com">Vai al sito</a>
```

Un attributo si scrive dentro il tag di apertura: `nome="valore"`. Le immagini usano `<img src="..." alt="descrizione">` (l'`alt` descrive l'immagine a chi non la vede).

# Esempio
```html
<ol>
  <li>Svegliati</li>
  <li>Programma</li>
</ol>
<a href="#inizio">Torna su</a>
```

# Esercizio
Completa la pagina: una lista **numerata** con tre ingredienti e un link alla sezione `#ricetta`.

# Codice
```html
<h2 id="ricetta">Pozione della forza</h2>
<___>
  <li>Acqua di fonte</li>
  <___>Bacche rosse</li>
  <li>Polvere di stelle</___>
</ol>
<a ___="#ricetta">Rileggi la ricetta</a>
```

# Test
```javascript
check("lista numerata", el("ol") !== null, "serve una lista <ol>");
check("tre ingredienti", all("ol > li").length === 3, "la lista deve avere 3 voci <li>");
check("seconda voce", text("ol > li:nth-child(2)") === "Bacche rosse", "la seconda voce deve essere 'Bacche rosse'");
check("link con href", el("a") && el("a").getAttribute("href") === "#ricetta", "il link deve avere href=\"#ricetta\"");
```

# Suggerimenti
1. Una lista numerata si apre con `<ol>` e si chiude con `</ol>`.
2. Ogni voce si apre con `<li>` e si chiude con `</li>`.
3. L'attributo che dice a un link dove andare è `href`.

# Soluzione
```html
<h2 id="ricetta">Pozione della forza</h2>
<ol>
  <li>Acqua di fonte</li>
  <li>Bacche rosse</li>
  <li>Polvere di stelle</li>
</ol>
<a href="#ricetta">Rileggi la ricetta</a>
```
