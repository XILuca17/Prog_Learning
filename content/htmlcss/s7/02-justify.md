---
title: "Distribuire in orizzontale: justify-content"
type: code
xp: 25
---

# Spiegazione
`justify-content` distribuisce i figli lungo la fila:

| Valore | Effetto |
|---|---|
| `flex-start` | tutti all'inizio |
| `center` | al centro |
| `space-between` | primo e ultimo ai bordi, spazio uguale in mezzo |
| `space-around` | spazio uguale attorno a ciascuno |

# Esempio
```html
<style>
  .menu {
    display: flex;
    justify-content: center;
  }
</style>

<nav class="menu"><a href="#">A</a><a href="#">B</a></nav>
```

# Esercizio
Nella `.barra`, metti il `.logo` tutto a sinistra e il `.profilo` tutto a destra usando flex e `justify-content`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<header class="barra">
  <span class="logo">Bit</span>
  <span class="profilo">Ada</span>
</header>
```

# Test
```javascript
check("flex", css(".barra", "display") === "flex", "display: flex");
check("space-between", css(".barra", "justify-content") === "space-between", "justify-content: space-between");
const b = el(".barra").getBoundingClientRect();
check("profilo a destra", Math.abs(el(".profilo").getBoundingClientRect().right - b.right) <= 1, "il profilo tocca il bordo destro");
```

# Suggerimenti
1. Primo e ultimo ai bordi: `space-between`.
2. Serve anche `display: flex`.

# Soluzione
```html
<style>
  .barra {
    display: flex;
    justify-content: space-between;
  }
</style>

<header class="barra">
  <span class="logo">Bit</span>
  <span class="profilo">Ada</span>
</header>
```
