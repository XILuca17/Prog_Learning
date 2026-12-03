---
title: "Boss: la barra dei comandi"
type: boss
xp: 120
---

# Spiegazione
Costruisci l'interfaccia di gioco con flexbox.

# Esempio
```html
<!-- scrivi qui -->
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="schermata">
  <div class="hud">
    <span class="vita">❤ 80</span>
    <span class="punti">1200</span>
  </div>
  <div class="mappa">Mappa</div>
  <div class="azioni">
    <button type="button">Attacca</button>
    <button type="button">Difendi</button>
    <button type="button">Magia</button>
  </div>
</div>
```

# Fase 1
La `.hud` è una fila flex con il `.vita` a sinistra e il `.punti` a destra, centrati in verticale.

# Test 1
```javascript
check("flex", css(".hud", "display") === "flex", "hud flex");
const h = el(".hud").getBoundingClientRect();
check("punti a destra", Math.abs(el(".punti").getBoundingClientRect().right - h.right) <= 1, "i punti al bordo destro");
check("centrati", css(".hud", "align-items") === "center", "align-items: center");
```

# Suggerimenti 1
1. `justify-content: space-between`.
2. `align-items: center`.

# Fase 2
La `.azioni` mette i pulsanti in fila con `8px` di spazio e, se non ci stanno, li manda a capo.

# Test 2
```javascript
check("flex", css(".azioni", "display") === "flex", "azioni flex");
check("gap", css(".azioni", "column-gap") === "8px", "gap 8px");
check("a capo", css(".azioni", "flex-wrap") === "wrap", "flex-wrap: wrap");
```

# Suggerimenti 2
1. `display: flex; gap: 8px; flex-wrap: wrap;`
2. Tutto sul contenitore `.azioni`.

# Fase 3
La `.schermata` è una colonna flex alta `300px`: la `.mappa` (in mezzo) deve occupare tutto lo spazio verticale lasciato libero da `.hud` e `.azioni`.

# Test 3
```javascript
check("colonna", css(".schermata", "flex-direction") === "column", "flex-direction: column");
const s = el(".schermata").getBoundingClientRect();
check("alta 300", Math.round(s.height) === 300, "height: 300px");
const tot = [".hud", ".mappa", ".azioni"].reduce((t, q) => t + el(q).getBoundingClientRect().height, 0);
check("la mappa riempie", Math.round(tot) >= 299, "la mappa ha flex: 1");
```

# Suggerimenti 3
1. `.schermata { display: flex; flex-direction: column; height: 300px; }`
2. `.mappa { flex: 1; }`

# Suggerimenti
1. `justify-content: space-between`.
2. `align-items: center`.

# Soluzione
```html
<style>
  .schermata {
    display: flex;
    flex-direction: column;
    height: 300px;
  }
  
  .hud {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  
  .mappa {
    flex: 1;
  }
  
  .azioni {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
</style>

<div class="schermata">
  <div class="hud">
    <span class="vita">❤ 80</span>
    <span class="punti">1200</span>
  </div>
  <div class="mappa">Mappa</div>
  <div class="azioni">
    <button type="button">Attacca</button>
    <button type="button">Difendi</button>
    <button type="button">Magia</button>
  </div>
</div>
```
