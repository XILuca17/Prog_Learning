---
title: "box-sizing: border-box"
type: code
xp: 25
---

# Spiegazione
Normalmente `width` **non** comprende padding e bordo: una scatola `width: 200px` con `padding: 20px` è larga 240px! Con `box-sizing: border-box` la larghezza **comprende tutto**, ed è molto più facile ragionare.

```css
* { box-sizing: border-box; }   /* per tutti gli elementi */
```

# Esempio
```html
<style>
  .a {
    box-sizing: border-box;
    width: 100px;
    padding: 10px;
  }
</style>

<div class="a">A</div>
```

# Esercizio
La `.colonna` ha `width: 200px`, `padding: 20px` e un bordo di `5px`. Aggiungi la proprietà che la fa restare larga **esattamente 200px**.

# Codice
```html
<style>
  .colonna {
    width: 200px;
    padding: 20px;
    border: 5px solid gray;
    /* scrivi qui */
  }
</style>

<div class="colonna">Colonna</div>
```

# Test
```javascript
check("larga 200px", Math.round(el(".colonna").getBoundingClientRect().width) === 200, "con box-sizing: border-box la larghezza totale resta 200px");
check("padding", css(".colonna", "padding-left") === "20px", "il padding resta 20px");
```

# Suggerimenti
1. La proprietà è `box-sizing`.
2. `box-sizing: border-box;`

# Soluzione
```html
<style>
  .colonna {
    width: 200px;
    padding: 20px;
    border: 5px solid gray;
    box-sizing: border-box;
  }
</style>

<div class="colonna">Colonna</div>
```
