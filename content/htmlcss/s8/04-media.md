---
title: "Responsive: media query"
type: code
xp: 25
---

# Spiegazione
Una **media query** applica delle regole **solo** in certe condizioni, ad esempio quando lo schermo è stretto:

```css
.colonne { display: flex; }

@media (max-width: 600px) {
  .colonne { flex-direction: column; }   /* sul telefono: in colonna */
}
```

Così la stessa pagina si adatta a telefono, tablet e computer.

# Esempio
```html
<style>
  .t {
    font-size: 24px;
  }
  
  @media (max-width: 500px) {
    .t {
      font-size: 16px;
    }
  }
</style>

<p class="t">Ciao</p>
```

# Esercizio
Rendi la `.griglia` di 3 colonne uguali; poi, con una media query `max-width: 600px`, falla diventare di **1 sola colonna**.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="griglia">
  <div>1</div><div>2</div><div>3</div>
</div>
```

# Test
```javascript
const regole = [...document.styleSheets].flatMap((s) => [...s.cssRules]);
const c = all(".griglia > div").map((x) => x.getBoundingClientRect());
check("tre colonne su schermo largo", c[0].top === c[2].top, "a 800px di larghezza le celle sono in fila (3 colonne)");
const mq = regole.find((r) => r.media && /max-width:\s*600px/.test(r.conditionText || r.media.mediaText));
check("media query", !!mq, "serve @media (max-width: 600px)");
check("una colonna", mq && [...mq.cssRules].some((r) => /\.griglia/.test(r.selectorText) && /^1fr$|^100%$|^auto$/.test(r.style.gridTemplateColumns.trim())), "dentro la media query, .griglia con grid-template-columns: 1fr");
```

# Suggerimenti
1. Prima la regola normale con `repeat(3, 1fr)`.
2. Poi `@media (max-width: 600px) { .griglia { grid-template-columns: 1fr; } }`.

# Soluzione
```html
<style>
  .griglia {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
  }
  
  @media (max-width: 600px) {
    .griglia {
      grid-template-columns: 1fr;
    }
  }
</style>

<div class="griglia">
  <div>1</div><div>2</div><div>3</div>
</div>
```
