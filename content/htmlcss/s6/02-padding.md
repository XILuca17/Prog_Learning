---
title: "Spazio interno: padding"
type: code
xp: 25
---

# Spiegazione
Il `padding` è lo spazio **tra il contenuto e il bordo**, dentro la scatola:

```css
.bottone {
  padding: 8px 16px;   /* 8px sopra e sotto, 16px a destra e sinistra */
}
```

Con un solo valore vale per tutti e quattro i lati; esistono anche `padding-top`, `padding-left`…

# Esempio
```html
<style>
  .fumetto {
    padding: 12px;
    background-color: lightyellow;
  }
</style>

<p class="fumetto">Ciao!</p>
```

# Esercizio
Dai al `.pulsante` un padding di `10px` sopra e sotto e `20px` a destra e a sinistra.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<button class="pulsante" type="button">Attacca</button>
```

# Test
```javascript
check("sopra e sotto", css(".pulsante", "padding-top") === "10px" && css(".pulsante", "padding-bottom") === "10px", "padding verticale 10px");
check("lati", css(".pulsante", "padding-left") === "20px" && css(".pulsante", "padding-right") === "20px", "padding orizzontale 20px");
```

# Suggerimenti
1. Con due valori: prima verticale, poi orizzontale.
2. `padding: 10px 20px;`

# Soluzione
```html
<style>
  .pulsante {
    padding: 10px 20px;
  }
</style>

<button class="pulsante" type="button">Attacca</button>
```
