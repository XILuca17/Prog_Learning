---
title: "Spazio tra i figli: gap"
type: code
xp: 25
---

# Spiegazione
`gap` mette uno spazio **fisso tra** i figli (non ai bordi). È molto più comodo dei margini.

```css
.icone {
  display: flex;
  gap: 12px;
}
```

# Esempio
```html
<style>
  .riga {
    display: flex;
    gap: 8px;
  }
</style>

<div class="riga"><span>A</span><span>B</span></div>
```

# Esercizio
Metti in fila gli `.slot` dell'inventario con `16px` di spazio tra l'uno e l'altro.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="inventario">
  <div class="slot">🗡</div>
  <div class="slot">🛡</div>
  <div class="slot">🧪</div>
</div>
```

# Test
```javascript
const s = all(".slot").map((x) => x.getBoundingClientRect());
check("in fila", s[0].top === s[2].top, "gli slot sono in fila");
check("spazio 16px", Math.round(s[1].left - s[0].right) === 16 && Math.round(s[2].left - s[1].right) === 16, "16px tra uno slot e l'altro");
```

# Suggerimenti
1. `display: flex` e poi `gap`.
2. `gap: 16px;`

# Soluzione
```html
<style>
  .inventario {
    display: flex;
    gap: 16px;
  }
</style>

<div class="inventario">
  <div class="slot">🗡</div>
  <div class="slot">🛡</div>
  <div class="slot">🧪</div>
</div>
```
