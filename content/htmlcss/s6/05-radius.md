---
title: "Angoli arrotondati"
type: code
xp: 25
---

# Spiegazione
`border-radius` arrotonda gli angoli. Con `50%` su un quadrato si ottiene un **cerchio**.

```css
.badge { border-radius: 8px; }
.avatar { width: 64px; height: 64px; border-radius: 50%; }
```

# Esempio
```html
<style>
  .tasto {
    border-radius: 12px;
    background-color: gold;
  }
</style>

<div class="tasto">OK</div>
```

# Esercizio
Trasforma `.gemma` in un cerchio: `80px` per `80px`, sfondo `crimson`, `border-radius: 50%`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="gemma"></div>
```

# Test
```javascript
const g = el(".gemma").getBoundingClientRect();
check("dimensioni", Math.round(g.width) === 80 && Math.round(g.height) === 80, "80px x 80px");
check("cerchio", css(".gemma", "border-top-left-radius") === "50%", "border-radius: 50%");
check("colore", css(".gemma", "background-color") === "rgb(220, 20, 60)", "sfondo crimson");
```

# Suggerimenti
1. Larghezza e altezza uguali.
2. `border-radius: 50%;`

# Soluzione
```html
<style>
  .gemma {
    width: 80px;
    height: 80px;
    background-color: crimson;
    border-radius: 50%;
  }
</style>

<div class="gemma"></div>
```
