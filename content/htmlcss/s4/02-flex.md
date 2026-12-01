---
title: Flexbox avanzato
type: fill
xp: 30
---

# Spiegazione
Oltre a `display: flex`, gli elementi flessibili si controllano con:

- `flex-wrap: wrap` → vanno a capo se non c'è spazio
- `flex-grow: 1` → l'elemento si allarga per occupare lo spazio libero
- `flex-shrink: 0` → l'elemento non si restringe
- `flex-basis: 200px` → dimensione di partenza
- scorciatoia: `flex: 1` (= grow 1, shrink 1, basis 0)
- `align-self` → allinea un solo elemento diversamente dagli altri
- `order` → cambia l'ordine visivo

# Esempio
```css
.barra { display: flex; }
.cerca { flex: 1; }              /* occupa tutto lo spazio rimasto */
.logo { flex-shrink: 0; }
```

# Esercizio
In una barra larga 500px ci sono il logo (100px fisso), il campo di ricerca e un pulsante (80px). Completa il CSS perché il campo di ricerca occupi **tutto lo spazio rimanente** e i tre elementi siano **centrati verticalmente**.

# Codice
```html
<style>
  .barra { display: ___; width: 500px; height: 60px; align-items: ___; }
  .logo { width: 100px; flex-shrink: 0; height: 40px; }
  .cerca { flex-___: 1; height: 20px; }
  .vai { width: 80px; flex-shrink: ___; height: 30px; }
</style>
<div class="barra"><div class="logo"></div><input class="cerca"><button class="vai">Vai</button></div>
```

# Test
```javascript
const w = (s) => Math.round(el(s).getBoundingClientRect().width);
const centro = (s) => { const r = el(s).getBoundingClientRect(); return Math.round(r.top + r.height / 2); };
check("flex", css(".barra", "display") === "flex", "la barra deve essere flex");
check("cerca riempie", w(".cerca") === 320, "il campo di ricerca deve occupare lo spazio restante (320px)");
check("pulsante fisso", w(".vai") === 80, "il pulsante deve restare largo 80px");
check("centrati", centro(".logo") === centro(".cerca") && centro(".cerca") === centro(".vai"), "gli elementi devono essere centrati verticalmente");
```

# Suggerimenti
1. Il contenitore usa `display: flex`; per centrare sull'asse verticale `align-items: center`.
2. Per far crescere un elemento si usa `flex-grow`.
3. Per impedire che il pulsante si restringa: `flex-shrink: 0`.

# Soluzione
```html
<style>
  .barra { display: flex; width: 500px; height: 60px; align-items: center; }
  .logo { width: 100px; flex-shrink: 0; height: 40px; }
  .cerca { flex-grow: 1; height: 20px; }
  .vai { width: 80px; flex-shrink: 0; height: 30px; }
</style>
<div class="barra"><div class="logo"></div><input class="cerca"><button class="vai">Vai</button></div>
```
