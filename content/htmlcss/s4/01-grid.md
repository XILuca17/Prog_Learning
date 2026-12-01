---
title: CSS Grid
type: code
xp: 30
---

# Spiegazione
**Grid** dispone gli elementi in righe **e** colonne contemporaneamente:

```css
.galleria {
  display: grid;
  grid-template-columns: repeat(3, 1fr);   /* 3 colonne uguali */
  gap: 10px;
}
.grande {
  grid-column: span 2;                     /* occupa 2 colonne */
}
```

- `fr` è una "frazione" dello spazio libero
- `grid-template-columns: 200px 1fr` → una colonna fissa e una elastica
- `repeat(auto-fill, minmax(120px, 1fr))` → tante colonne quante ne stanno
- `grid-template-areas` permette di disegnare il layout con dei nomi

# Esempio
```css
.pagina {
  display: grid;
  grid-template-areas: "testa testa" "menu contenuto";
  grid-template-columns: 150px 1fr;
}
header { grid-area: testa; }
```

# Esercizio
Trasforma `.griglia` (larga 600px) in una griglia con **3 colonne uguali** e uno spazio di **12px**. L'elemento `.lungo` deve occupare **2 colonne**.

# Codice
```html
<style>
  .griglia { width: 600px; }
  /* scrivi qui */
</style>
<div class="griglia">
  <div class="lungo">A</div><div>B</div><div>C</div><div>D</div><div>E</div>
</div>
```

# Test
```javascript
const g = el(".griglia");
check("grid", css(".griglia", "display") === "grid", "serve display: grid");
check("tre colonne", css(".griglia", "grid-template-columns").split(" ").length === 3, "servono 3 colonne");
check("gap", css(".griglia", "column-gap") === "12px", "serve gap: 12px");
const celle = [...g.children].map((c) => c.getBoundingClientRect());
check("colonne uguali", Math.round(celle[1].width) === Math.round(celle[3].width) && Math.round(celle[1].width) === 192, "le colonne devono essere uguali (192px)");
check("lungo su 2 colonne", Math.round(celle[0].width) === 192 * 2 + 12, ".lungo deve occupare 2 colonne");
```

# Suggerimenti
1. `.griglia { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }`
2. `.lungo { grid-column: span 2; }`

# Soluzione
```html
<style>
  .griglia { width: 600px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
  .lungo { grid-column: span 2; }
</style>
<div class="griglia">
  <div class="lungo">A</div><div>B</div><div>C</div><div>D</div><div>E</div>
</div>
```
