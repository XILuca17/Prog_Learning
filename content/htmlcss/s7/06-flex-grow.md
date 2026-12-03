---
title: "Andare a capo e crescere: flex-wrap e flex"
type: code
xp: 25
---

# Spiegazione
- `flex-wrap: wrap` sul contenitore: se i figli non ci stanno, **vanno a capo**
- `flex: 1` su un figlio: **prende tutto lo spazio** rimasto (con più figli `flex: 1` lo dividono in parti uguali)

```css
.riga { display: flex; }
.ricerca { flex: 1; }     /* si allarga */
```

# Esempio
```html
<style>
  .r {
    display: flex;
  }
  .campo {
    flex: 1;
  }
</style>

<div class="r"><input class="campo"><button type="button">Vai</button></div>
```

# Esercizio
Nella `.chat` (flex), fai in modo che il `.messaggio` occupi tutto lo spazio lasciato libero dal pulsante `.invia`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="chat">
  <input class="messaggio" aria-label="Messaggio">
  <button class="invia" type="button">Invia</button>
</div>
```

# Test
```javascript
const c = el(".chat").getBoundingClientRect();
const m = el(".messaggio").getBoundingClientRect();
const b = el(".invia").getBoundingClientRect();
check("in fila", Math.abs(m.top - b.top) < 5, "messaggio e pulsante sulla stessa riga");
check("riempie", Math.round(m.width + b.width) >= Math.round(c.width) - 1, "il messaggio occupa tutto lo spazio libero (flex: 1)");
```

# Suggerimenti
1. Il contenitore è flex.
2. Sul campo: `flex: 1;`

# Soluzione
```html
<style>
  .chat {
    display: flex;
  }
  
  .messaggio {
    flex: 1;
  }
</style>

<div class="chat">
  <input class="messaggio" aria-label="Messaggio">
  <button class="invia" type="button">Invia</button>
</div>
```
