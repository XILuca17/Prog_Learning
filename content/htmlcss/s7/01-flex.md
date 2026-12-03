---
title: "Mettere in fila: display flex"
type: code
xp: 25
---

# Spiegazione
Con `display: flex` un contenitore mette i suoi **figli in fila**, uno accanto all'altro:

```css
.barra {
  display: flex;
}
```

Il contenitore si chiama *flex container*, i figli *flex item*.

# Esempio
```html
<style>
  .fila {
    display: flex;
  }
</style>

<div class="fila"><div>A</div><div>B</div></div>
```

# Esercizio
Metti in fila orizzontale le tre `.carta` dentro `.mano`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<div class="mano">
  <div class="carta">1</div>
  <div class="carta">2</div>
  <div class="carta">3</div>
</div>
```

# Test
```javascript
check("flex", css(".mano", "display") === "flex", ".mano con display: flex");
const c = all(".carta").map((x) => x.getBoundingClientRect().top);
check("in fila", c[0] === c[1] && c[1] === c[2], "le carte sono sulla stessa riga");
```

# Suggerimenti
1. Il `display: flex` va sul **contenitore**.
2. `.mano { display: flex; }`

# Soluzione
```html
<style>
  .mano {
    display: flex;
  }
</style>

<div class="mano">
  <div class="carta">1</div>
  <div class="carta">2</div>
  <div class="carta">3</div>
</div>
```
