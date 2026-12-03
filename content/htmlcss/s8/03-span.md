---
title: "Celle più grandi: grid-column"
type: code
xp: 25
---

# Spiegazione
Un figlio può occupare **più colonne** con `grid-column: span N`:

```css
.titolo {
  grid-column: span 3;   /* largo 3 colonne */
}
```

Con `grid-column: 1 / -1` occupa tutta la riga, qualunque sia il numero di colonne.

# Esempio
```html
<style>
  .g {
    display: grid;
    grid-template-columns: 1fr 1fr;
  }
  .largo {
    grid-column: span 2;
  }
</style>

<div class="g"><div class="largo">Lungo</div><div>a</div><div>b</div></div>
```

# Esercizio
La `.pagina` ha 3 colonne uguali: fai in modo che l'`.intestazione` occupi **tutta la prima riga**.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="pagina">
  <div class="intestazione">Titolo</div>
  <div>A</div><div>B</div><div>C</div>
</div>
```

# Test
```javascript
const p = el(".pagina").getBoundingClientRect();
const h = el(".intestazione").getBoundingClientRect();
check("tutta la riga", Math.abs(h.width - p.width) <= 1, "l'intestazione è larga quanto la griglia");
const c = all(".pagina > div:not(.intestazione)").map((x) => x.getBoundingClientRect());
check("tre colonne sotto", c[0].top === c[2].top && c[0].top >= h.bottom, "A, B, C nella riga sotto");
```

# Suggerimenti
1. Prima la griglia di 3 colonne sulla `.pagina`.
2. `.intestazione { grid-column: 1 / -1; }` (oppure `span 3`).

# Soluzione
```html
<style>
  .pagina {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
  }
  
  .intestazione {
    grid-column: 1 / -1;
  }
</style>

<div class="pagina">
  <div class="intestazione">Titolo</div>
  <div>A</div><div>B</div><div>C</div>
</div>
```
