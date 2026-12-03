---
title: "Larghezza e altezza"
type: code
xp: 25
---

# Spiegazione
Ogni elemento è una **scatola**. `width` e `height` ne fissano le dimensioni:

```css
.carta {
  width: 200px;
  height: 120px;
}
```

Si possono usare anche percentuali (`width: 50%` = metà del contenitore).

# Esempio
```html
<style>
  .quadro {
    width: 150px;
    height: 150px;
    background-color: teal;
  }
</style>

<div class="quadro">Quadro</div>
```

# Esercizio
Dai alla `.carta` una larghezza di `240px` e un'altezza di `160px`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="carta">Carta da gioco</div>
```

# Test
```javascript
const c = el(".carta").getBoundingClientRect();
check("larghezza", Math.round(c.width) === 240, "width: 240px");
check("altezza", Math.round(c.height) === 160, "height: 160px");
```

# Suggerimenti
1. Due dichiarazioni: `width` e `height`.
2. Le misure in `px`.

# Soluzione
```html
<style>
  .carta {
    width: 240px;
    height: 160px;
  }
</style>

<div class="carta">Carta da gioco</div>
```
