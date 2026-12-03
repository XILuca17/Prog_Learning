---
title: "Bordi"
type: code
xp: 25
---

# Spiegazione
Il bordo ha tre parti: **spessore**, **stile** e **colore**, scritte di solito insieme:

```css
.cornice {
  border: 3px solid black;
}
```

Stili comuni: `solid`, `dashed` (tratteggiato), `dotted` (puntini).

# Esempio
```html
<style>
  .box {
    border: 2px dashed purple;
  }
</style>

<div class="box">Box</div>
```

# Esercizio
Dai alla `.pergamena` un bordo `4px`, continuo (`solid`) e di colore `#8b4513`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="pergamena">Antica mappa</div>
```

# Test
```javascript
check("spessore", css(".pergamena", "border-top-width") === "4px", "spessore 4px");
check("stile", css(".pergamena", "border-left-style") === "solid", "stile solid");
check("colore", css(".pergamena", "border-bottom-color") === "rgb(139, 69, 19)", "colore #8b4513");
```

# Suggerimenti
1. `border: spessore stile colore;`
2. `border: 4px solid #8b4513;`

# Soluzione
```html
<style>
  .pergamena {
    border: 4px solid #8b4513;
  }
</style>

<div class="pergamena">Antica mappa</div>
```
