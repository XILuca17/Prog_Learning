---
title: "Allineare in verticale: align-items"
type: code
xp: 25
---

# Spiegazione
`align-items` allinea i figli **nell'altra direzione** (in verticale, per una fila):

- `flex-start`, `center`, `flex-end`
- `stretch` (predefinito): li allunga per riempire l'altezza

Il classico **centro perfetto**: `justify-content: center` + `align-items: center`.

# Esempio
```html
<style>
  .scena {
    display: flex;
    align-items: center;
    height: 100px;
  }
</style>

<div class="scena"><p>Ciao</p></div>
```

# Esercizio
Centra perfettamente (in orizzontale e in verticale) il `.bottone` dentro lo `.schermo`, che è alto `200px`.

# Codice
```html
<style>
  .schermo {
    height: 200px;
    /* scrivi qui */
  }
</style>

<div class="schermo">
  <button class="bottone" type="button">Start</button>
</div>
```

# Test
```javascript
const s = el(".schermo").getBoundingClientRect();
const b = el(".bottone").getBoundingClientRect();
check("alto 200px", Math.round(s.height) === 200, "lo schermo resta alto 200px");
check("centro orizzontale", Math.abs((b.left + b.right) / 2 - (s.left + s.right) / 2) <= 1, "centrato in orizzontale");
check("centro verticale", Math.abs((b.top + b.bottom) / 2 - (s.top + s.bottom) / 2) <= 1, "centrato in verticale");
```

# Suggerimenti
1. Tre proprietà sul contenitore oltre all'altezza.
2. `justify-content: center; align-items: center;`

# Soluzione
```html
<style>
  .schermo {
    height: 200px;
    display: flex;
    justify-content: center;
    align-items: center;
  }
</style>

<div class="schermo">
  <button class="bottone" type="button">Start</button>
</div>
```
