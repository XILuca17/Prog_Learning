---
title: "Boss: il negozio di pozioni"
type: boss
xp: 140
---

# Spiegazione
La Strega del CSS ha incantato la vetrina del suo negozio: per spezzare l'incantesimo devi darle uno stile impeccabile usando **variabili, selettori avanzati, specificità, box model e posizionamento**.

# Esempio
```css
:root { --oro: rgb(255, 211, 92); }
.prodotto:nth-child(odd) { background: var(--oro); }
```

# Esercizio
L'HTML della vetrina è già pronto: scrivi solo il CSS.

# Codice
```html
<style>
  /* scrivi qui il CSS */
</style>
<ul class="vetrina">
  <li class="pozione">Pozione rossa <span class="prezzo">5</span></li>
  <li class="pozione">Pozione blu <span class="prezzo">7</span></li>
  <li class="pozione esaurita">Elisir d'oro <span class="prezzo">50</span></li>
</ul>
```

# Fase 1
Definisci in `:root` la variabile `--bordo` con valore `rgb(106, 58, 178)` e usala per dare a ogni `.pozione` un bordo `3px solid var(--bordo)`. Le pozioni devono avere `box-sizing: border-box`, larghezza `240px` e `padding: 10px`.

# Test 1
```javascript
const p = el(".pozione");
check("variabile", getComputedStyle(document.documentElement).getPropertyValue("--bordo").trim() === "rgb(106, 58, 178)", "definisci --bordo in :root");
check("bordo", css(".pozione", "border-top-color") === "rgb(106, 58, 178)" && css(".pozione", "border-top-width") === "3px", "ogni pozione deve avere un bordo di 3px con var(--bordo)");
check("larghezza totale", Math.round(p.getBoundingClientRect().width) === 240, "ogni pozione deve misurare 240px in totale");
```

# Fase 2
Le pozioni in posizione **dispari** devono avere lo sfondo `rgb(255, 240, 200)`, le altre no. La pozione `.esaurita` deve avere il testo barrato (`text-decoration: line-through`) e opacità `0.5`, anche se è in posizione dispari.

# Test 2
```javascript
const li = all(".pozione");
check("dispari colorate", getComputedStyle(li[0]).backgroundColor === "rgb(255, 240, 200)", "la prima pozione deve avere lo sfondo colorato");
check("pari normali", getComputedStyle(li[1]).backgroundColor !== "rgb(255, 240, 200)", "la seconda no");
check("esaurita barrata", getComputedStyle(li[2]).textDecorationLine === "line-through", "la pozione esaurita deve essere barrata");
check("esaurita trasparente", getComputedStyle(li[2]).opacity === "0.5", "la pozione esaurita deve avere opacità 0.5");
```

# Fase 3
Ogni `.pozione` diventa il riferimento per il suo `.prezzo` (`position: relative`), e il `.prezzo` va nell'angolo **in alto a destra** della pozione (`position: absolute`, `top: 0`, `right: 0`).

# Test 3
```javascript
const li = all(".pozione");
const ok = li.every((x) => {
  const a = x.getBoundingClientRect();
  const b = x.querySelector(".prezzo").getBoundingClientRect();
  return Math.round(b.top) === Math.round(a.top + 3) && Math.round(b.right) === Math.round(a.right - 3);
});
check("pozione relative", css(".pozione", "position") === "relative", "le pozioni devono essere position: relative");
check("prezzo absolute", css(".prezzo", "position") === "absolute", "il prezzo deve essere position: absolute");
check("nell'angolo", ok, "il prezzo deve stare nell'angolo in alto a destra (dentro il bordo)");
```

# Suggerimenti
1. `:root { --bordo: rgb(106, 58, 178); }` e `.pozione { box-sizing: border-box; width: 240px; padding: 10px; border: 3px solid var(--bordo); }`.
2. `.pozione:nth-child(odd)` per lo sfondo, e `.pozione.esaurita` (più specifico) per barrato e opacità.
3. `.pozione { position: relative; }` e `.prezzo { position: absolute; top: 0; right: 0; }`.

# Soluzione
```html
<style>
  :root { --bordo: rgb(106, 58, 178); }
  .vetrina { list-style: none; padding: 0; }
  .pozione {
    box-sizing: border-box;
    width: 240px;
    padding: 10px;
    border: 3px solid var(--bordo);
    position: relative;
    margin-bottom: 6px;
  }
  .pozione:nth-child(odd) { background-color: rgb(255, 240, 200); }
  .pozione.esaurita { text-decoration: line-through; opacity: 0.5; }
  .prezzo { position: absolute; top: 0; right: 0; }
</style>
<ul class="vetrina">
  <li class="pozione">Pozione rossa <span class="prezzo">5</span></li>
  <li class="pozione">Pozione blu <span class="prezzo">7</span></li>
  <li class="pozione esaurita">Elisir d'oro <span class="prezzo">50</span></li>
</ul>
```
