---
title: "Animazioni morbide: transition"
type: code
xp: 25
---

# Spiegazione
`transition` fa cambiare una proprietà **gradualmente** invece che di colpo:

```css
.bottone {
  background-color: gray;
  transition: background-color 0.3s;
}
.bottone:hover { background-color: gold; }
```

Si scrive la proprietà da animare e la durata (`0.3s` = 3 decimi di secondo).

# Esempio
```html
<style>
  .c {
    transition: transform 0.5s;
  }
  .c:hover {
    transform: scale(1.1);
  }
</style>

<div class="c">Box</div>
```

# Esercizio
Fai in modo che la `.moneta` cambi la sua `transform` in `0.4s`, e che al passaggio del mouse si ingrandisca con `transform: scale(1.2)`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="moneta">🪙</div>
```

# Test
```javascript
const regole = [...document.styleSheets].flatMap((s) => [...s.cssRules]);
check("durata", css(".moneta", "transition-duration") === "0.4s", "transition di 0.4s sulla moneta");
check("proprietà", /transform|all/.test(css(".moneta", "transition-property")), "la transizione riguarda transform");
const h = regole.find((r) => /\.moneta:hover/.test(r.selectorText || ""));
check("ingrandimento", h && /scale\(1\.2\)/.test(h.style.transform), ".moneta:hover con transform: scale(1.2)");
```

# Suggerimenti
1. `.moneta { transition: transform 0.4s; }`
2. `.moneta:hover { transform: scale(1.2); }`

# Soluzione
```html
<style>
  .moneta {
    transition: transform 0.4s;
  }
  
  .moneta:hover {
    transform: scale(1.2);
  }
</style>

<div class="moneta">🪙</div>
```
