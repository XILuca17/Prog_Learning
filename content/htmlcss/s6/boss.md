---
title: "Boss: la carta collezionabile"
type: boss
xp: 120
---

# Spiegazione
Disegna una carta da collezione con il modello a scatola.

# Esempio
```html
<!-- scrivi qui -->
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="carta">
  <img class="ritratto" src="" alt="Ritratto del drago">
  <h2>Drago di Bit</h2>
  <span class="costo">7</span>
  <p class="descrizione-lunga">Una lunga storia...</p>
</div>
```

# Fase 1
La `.carta` deve essere larga **esattamente** `220px` in totale, con `padding: 16px`, bordo `3px solid gold` e angoli arrotondati di `12px`.

# Test 1
```javascript
check("larghezza totale", Math.round(el(".carta").getBoundingClientRect().width) === 220, "220px compresi padding e bordo (border-box)");
check("bordo", css(".carta", "border-top-width") === "3px" && css(".carta", "border-top-color") === "rgb(255, 215, 0)", "bordo 3px gold");
check("angoli", css(".carta", "border-top-left-radius") === "12px", "border-radius 12px");
```

# Suggerimenti 1
1. Serve `box-sizing: border-box`.
2. Poi width, padding, border e border-radius.

# Fase 2
La `.carta` è centrata nella pagina (`margin` con `auto`) e l'immagine `.ritratto` è un cerchio di `96px`, mostrato come blocco centrato.

# Test 2
```javascript
const r = el(".carta").getBoundingClientRect();
check("carta centrata", Math.abs(r.left - (document.documentElement.clientWidth - r.right)) <= 2, "margin auto ai lati");
const i = el(".ritratto").getBoundingClientRect();
check("cerchio", Math.round(i.width) === 96 && css(".ritratto", "border-top-left-radius") === "50%", "96px e border-radius 50%");
check("blocco", css(".ritratto", "display") === "block", "display: block");
```

# Suggerimenti 2
1. `.carta { margin: 0 auto; }`
2. `.ritratto { display: block; width: 96px; height: 96px; border-radius: 50%; margin: 0 auto; }`

# Fase 3
Nascondi la `.descrizione-lunga` e dai al `.costo` (uno span) `display: inline-block`, `padding: 4px 8px` e sfondo `purple`.

# Test 3
```javascript
check("nascosta", css(".descrizione-lunga", "display") === "none", "descrizione nascosta");
check("costo", css(".costo", "display") === "inline-block" && css(".costo", "padding-left") === "8px" && css(".costo", "background-color") === "rgb(128, 0, 128)", "costo: inline-block, padding 4px 8px, sfondo purple");
```

# Suggerimenti 3
1. `display: none;`
2. Il costo: tre dichiarazioni.

# Suggerimenti
1. Serve `box-sizing: border-box`.
2. Poi width, padding, border e border-radius.

# Soluzione
```html
<style>
  .carta {
    box-sizing: border-box;
    width: 220px;
    padding: 16px;
    border: 3px solid gold;
    border-radius: 12px;
    margin: 0 auto;
  }
  
  .ritratto {
    display: block;
    width: 96px;
    height: 96px;
    border-radius: 50%;
    margin: 0 auto;
  }
  
  .descrizione-lunga {
    display: none;
  }
  
  .costo {
    display: inline-block;
    padding: 4px 8px;
    background-color: purple;
  }
</style>

<div class="carta">
  <img class="ritratto" src="" alt="Ritratto del drago">
  <h2>Drago di Bit</h2>
  <span class="costo">7</span>
  <p class="descrizione-lunga">Una lunga storia...</p>
</div>
```
