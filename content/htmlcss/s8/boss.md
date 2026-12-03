---
title: "Boss: il Re Spettro dei fogli di stile"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss vuole una pagina che si adatta a ogni schermo.

# Esempio
```html
<!-- scrivi qui -->
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```html
<style>
  .oggetto {
    height: 80px;
  }
  
  /* scrivi qui */
</style>

<div class="vetrina">
  <h2 class="titolo">Negozio di Bit</h2>
  <div class="oggetto">Spada <span class="prezzo">50</span></div>
  <div class="oggetto">Scudo <span class="prezzo">40</span></div>
  <div class="oggetto">Pozione <span class="prezzo">5</span></div>
</div>
```

# Fase 1
Su `:root` definisci `--accento: #ff4fd8`. La `.vetrina` è una griglia di 3 colonne uguali con `12px` di spazio; il `.titolo` occupa tutta la prima riga ed è colorato con `var(--accento)`.

# Test 1
```javascript
check("variabile", getComputedStyle(document.documentElement).getPropertyValue("--accento").trim().toLowerCase() === "#ff4fd8", "--accento su :root");
const it = all(".vetrina .oggetto").map((x) => x.getBoundingClientRect());
check("tre colonne", it[0].top === it[2].top && Math.round(it[1].left - it[0].right) === 12, "3 colonne con gap 12px");
check("titolo largo", Math.abs(el(".titolo").getBoundingClientRect().width - el(".vetrina").getBoundingClientRect().width) <= 1, "il titolo occupa tutta la riga");
check("colore", css(".titolo", "color") === "rgb(255, 79, 216)", "titolo color: var(--accento)");
```

# Suggerimenti 1
1. `grid-template-columns: repeat(3, 1fr); gap: 12px;`
2. `.titolo { grid-column: 1 / -1; color: var(--accento); }`

# Fase 2
Ogni `.oggetto` è `position: relative`; il suo `.prezzo` sta nell'angolo in basso a destra. Al passaggio del mouse l'oggetto si alza con `transform: translateY(-4px)`, con una `transition` di `0.2s`.

# Test 2
```javascript
const regole = [...document.styleSheets].flatMap((s) => [...s.cssRules]);
const o = el(".oggetto").getBoundingClientRect();
const p = el(".oggetto .prezzo").getBoundingClientRect();
check("prezzo in basso a destra", Math.abs(p.right - o.right) <= 1 && Math.abs(p.bottom - o.bottom) <= 1, "prezzo absolute con bottom: 0 e right: 0");
check("transizione", css(".oggetto", "transition-duration") === "0.2s", "transition 0.2s");
const h = regole.find((r) => /\.oggetto:hover/.test(r.selectorText || ""));
check("hover", h && /translateY\(-4px\)/.test(h.style.transform), ".oggetto:hover con translateY(-4px)");
```

# Suggerimenti 2
1. `.oggetto { position: relative; transition: transform 0.2s; }`
2. `.prezzo { position: absolute; bottom: 0; right: 0; }`

# Fase 3
Con `@media (max-width: 600px)` la `.vetrina` diventa di **1 colonna** e il `.titolo` passa a `font-size: 20px`.

# Test 3
```javascript
const regole = [...document.styleSheets].flatMap((s) => [...s.cssRules]);
const mq = regole.find((r) => r.media && /max-width:\s*600px/.test(r.conditionText || r.media.mediaText));
check("media query", !!mq, "serve @media (max-width: 600px)");
const dentro = mq ? [...mq.cssRules] : [];
check("una colonna", dentro.some((r) => /\.vetrina/.test(r.selectorText) && /^1fr$/.test(r.style.gridTemplateColumns.trim())), ".vetrina con 1fr nella media query");
check("titolo piccolo", dentro.some((r) => /\.titolo/.test(r.selectorText) && r.style.fontSize === "20px"), ".titolo con font-size 20px nella media query");
```

# Suggerimenti 3
1. Le regole dentro `@media (max-width: 600px) { ... }`.
2. `.vetrina { grid-template-columns: 1fr; }`

# Suggerimenti
1. `grid-template-columns: repeat(3, 1fr); gap: 12px;`
2. `.titolo { grid-column: 1 / -1; color: var(--accento); }`

# Soluzione
```html
<style>
  :root {
    --accento: #ff4fd8;
  }
  
  .vetrina {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
  }
  
  .titolo {
    grid-column: 1 / -1;
    color: var(--accento);
  }
  
  .oggetto {
    position: relative;
    height: 80px;
    transition: transform 0.2s;
  }
  
  .oggetto:hover {
    transform: translateY(-4px);
  }
  
  .prezzo {
    position: absolute;
    bottom: 0;
    right: 0;
  }
  
  @media (max-width: 600px) {
    .vetrina {
      grid-template-columns: 1fr;
    }
  
    .titolo {
      font-size: 20px;
    }
  }
</style>

<div class="vetrina">
  <h2 class="titolo">Negozio di Bit</h2>
  <div class="oggetto">Spada <span class="prezzo">50</span></div>
  <div class="oggetto">Scudo <span class="prezzo">40</span></div>
  <div class="oggetto">Pozione <span class="prezzo">5</span></div>
</div>
```
