---
title: "Colori e sfondi"
type: code
xp: 25
---

# Spiegazione
I colori si scrivono con un nome (`red`), in esadecimale (`#ff0000`) o con `rgb(255, 0, 0)`.

- `color`: colore del **testo**
- `background-color`: colore dello **sfondo**

```css
.carta {
  color: #ffffff;
  background-color: #222244;
}
```

# Esempio
```html
<style>
  .notte {
    color: #ffd35c;
    background-color: #111133;
  }
</style>

<div class="notte">Stelle</div>
```

# Esercizio
Dai alla classe `.bottone` il testo bianco (`#ffffff`) e lo sfondo `#2e7d32`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<button class="bottone" type="button">Gioca</button>
```

# Test
```javascript
check("testo bianco", css(".bottone", "color") === "rgb(255, 255, 255)", "color: #ffffff");
check("sfondo verde", css(".bottone", "background-color") === "rgb(46, 125, 50)", "background-color: #2e7d32");
```

# Suggerimenti
1. Due dichiarazioni nella stessa regola.
2. `background-color: #2e7d32;`

# Soluzione
```html
<style>
  .bottone {
    color: #ffffff;
    background-color: #2e7d32;
  }
</style>

<button class="bottone" type="button">Gioca</button>
```
