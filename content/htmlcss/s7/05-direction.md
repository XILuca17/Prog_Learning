---
title: "In colonna: flex-direction"
type: code
xp: 25
---

# Spiegazione
`flex-direction: column` mette i figli **in colonna** invece che in fila. Attenzione: ora `justify-content` lavora in verticale e `align-items` in orizzontale!

```css
.menu-laterale {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
```

# Esempio
```html
<style>
  .pila {
    display: flex;
    flex-direction: column;
  }
</style>

<div class="pila"><div>1</div><div>2</div></div>
```

# Esercizio
Disponi i pulsanti di `.comandi` in **colonna**, con `10px` di spazio tra loro e allineati al **centro** in orizzontale.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="comandi">
  <button type="button">Nuova partita</button>
  <button type="button">Carica</button>
  <button type="button">Esci</button>
</div>
```

# Test
```javascript
const b = all(".comandi button").map((x) => x.getBoundingClientRect());
check("colonna", b[0].bottom <= b[1].top && b[1].bottom <= b[2].top, "i pulsanti sono uno sotto l'altro");
check("spazio", Math.round(b[1].top - b[0].bottom) === 10, "10px tra i pulsanti");
const c = el(".comandi").getBoundingClientRect();
check("centrati", Math.abs((b[1].left + b[1].right) / 2 - (c.left + c.right) / 2) <= 1, "centrati in orizzontale (align-items: center)");
```

# Suggerimenti
1. `flex-direction: column;`
2. In colonna il centro orizzontale si fa con `align-items: center`.

# Soluzione
```html
<style>
  .comandi {
    display: flex;
    flex-direction: column;
    gap: 10px;
    align-items: center;
  }
</style>

<div class="comandi">
  <button type="button">Nuova partita</button>
  <button type="button">Carica</button>
  <button type="button">Esci</button>
</div>
```
