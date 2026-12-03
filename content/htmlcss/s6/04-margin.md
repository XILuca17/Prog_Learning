---
title: "Spazio esterno: margin"
type: code
xp: 25
---

# Spiegazione
Il `margin` è lo spazio **fuori** dal bordo, tra un elemento e gli altri. Funziona come il padding (1, 2 o 4 valori).

Un trucco: `margin: 0 auto` **centra** orizzontalmente una scatola che ha una larghezza fissa.

```css
.pagina {
  width: 600px;
  margin: 0 auto;
}
```

# Esempio
```html
<style>
  .stacco {
    margin: 24px 0;
  }
</style>

<p class="stacco">Uno</p>
<p class="stacco">Due</p>
```

# Esercizio
Dai alla `.finestra` larghezza `300px`, margine sopra e sotto di `20px` e centrala orizzontalmente con `auto`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="finestra">Dialogo</div>
```

# Test
```javascript
check("margine verticale", css(".finestra", "margin-top") === "20px" && css(".finestra", "margin-bottom") === "20px", "margin 20px sopra e sotto");
const r = el(".finestra").getBoundingClientRect();
const largh = document.documentElement.clientWidth;
check("centrata", Math.abs(r.left - (largh - r.right)) <= 2 && Math.round(r.width) === 300, "larga 300px e centrata (margin auto ai lati)");
```

# Suggerimenti
1. `margin: 20px auto;`
2. Serve anche `width: 300px;`.

# Soluzione
```html
<style>
  .finestra {
    width: 300px;
    margin: 20px auto;
  }
</style>

<div class="finestra">Dialogo</div>
```
