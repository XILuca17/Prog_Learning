---
title: "Stati: :hover e :focus"
type: code
xp: 25
---

# Spiegazione
Le **pseudo-classi** colpiscono un elemento in un certo **stato**:

- `:hover`: quando il mouse ci passa sopra
- `:focus-visible`: quando è selezionato con la tastiera (importante per l'accessibilità!)

```css
.bottone:hover { background-color: gold; }
.bottone:focus-visible { outline: 3px solid blue; }
```

# Esempio
```html
<style>
  .l:hover {
    color: red;
  }
</style>

<a class="l" href="#">Link</a>
```

# Esercizio
Al passaggio del mouse lo `.slot` deve avere lo sfondo `gold`; quando è selezionato da tastiera (`:focus-visible`) un `outline` di `3px solid white`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<button class="slot" type="button">Spada</button>
```

# Test
```javascript
const regole = [...document.styleSheets].flatMap((s) => [...s.cssRules]);
const h = regole.find((r) => /\.slot:hover/.test(r.selectorText || ""));
check("hover", h && h.style.backgroundColor === "gold", "serve .slot:hover con background-color: gold");
const f = regole.find((r) => /\.slot:focus-visible/.test(r.selectorText || ""));
check("focus", f && /3px/.test(f.style.outline) && /solid/.test(f.style.outline), "serve .slot:focus-visible con outline: 3px solid white");
```

# Suggerimenti
1. Due regole: `.slot:hover` e `.slot:focus-visible`.
2. Niente spazio tra `.slot` e i due punti.

# Soluzione
```html
<style>
  .slot:hover {
    background-color: gold;
  }
  
  .slot:focus-visible {
    outline: 3px solid white;
  }
</style>

<button class="slot" type="button">Spada</button>
```
