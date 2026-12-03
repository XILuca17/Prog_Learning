---
title: "Griglie: display grid"
type: code
xp: 25
---

# Spiegazione
`display: grid` dispone i figli in **righe e colonne**. `grid-template-columns` elenca la larghezza di ogni colonna:

```css
.galleria {
  display: grid;
  grid-template-columns: 100px 100px 100px;   /* 3 colonne */
}
```

I figli riempiono le celle in ordine, andando a capo da soli.

# Esempio
```html
<style>
  .g {
    display: grid;
    grid-template-columns: 50px 50px;
  }
</style>

<div class="g"><div>1</div><div>2</div><div>3</div><div>4</div></div>
```

# Esercizio
Disponi le 6 `.cella` della `.scacchiera` in una griglia di **3 colonne** larghe `80px`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="scacchiera">
  <div class="cella">1</div><div class="cella">2</div><div class="cella">3</div>
  <div class="cella">4</div><div class="cella">5</div><div class="cella">6</div>
</div>
```

# Test
```javascript
check("grid", css(".scacchiera", "display") === "grid", "display: grid");
const c = all(".cella").map((x) => x.getBoundingClientRect());
check("tre per riga", c[0].top === c[2].top && c[3].top > c[2].top, "3 celle per riga, poi a capo");
check("larghe 80", Math.round(c[0].width) === 80, "colonne di 80px");
```

# Suggerimenti
1. `display: grid;` sul contenitore.
2. `grid-template-columns: 80px 80px 80px;`

# Soluzione
```html
<style>
  .scacchiera {
    display: grid;
    grid-template-columns: 80px 80px 80px;
  }
</style>

<div class="scacchiera">
  <div class="cella">1</div><div class="cella">2</div><div class="cella">3</div>
  <div class="cella">4</div><div class="cella">5</div><div class="cella">6</div>
</div>
```
