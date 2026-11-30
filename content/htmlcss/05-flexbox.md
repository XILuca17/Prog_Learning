---
title: Impaginare con Flexbox
type: code
xp: 30
---

# Spiegazione
**Flexbox** serve a disporre gli elementi in riga o in colonna. Si attiva sul contenitore:

```css
.barra {
  display: flex;
  flex-direction: row;          /* oppure column */
  justify-content: space-between; /* distribuzione sull'asse principale */
  align-items: center;          /* allineamento sull'altro asse */
  gap: 10px;                    /* spazio tra gli elementi */
}
```

Il **box model**: ogni elemento ha contenuto, `padding` (spazio interno), `border` (bordo) e `margin` (spazio esterno).

# Esempio
```html
<style>
  .riga { display: flex; gap: 8px; }
  .riga div { padding: 8px; border: 2px solid black; }
</style>
<div class="riga"><div>A</div><div>B</div><div>C</div></div>
```

# Esercizio
Hai una barra con tre pulsanti. Scrivi il CSS di `.barra` in modo che:
- sia un contenitore **flex**
- gli elementi siano distribuiti con `justify-content: space-between`
- ci sia uno spazio (`gap`) di **12px**
- abbia un `padding` di **8px**

# Codice
```html
<style>
  .barra {
    /* scrivi qui */
  }
  .barra button { font-size: 16px; }
</style>
<div class="barra">
  <button>Gioca</button>
  <button>Opzioni</button>
  <button>Esci</button>
</div>
```

# Test
```javascript
check("display flex", css(".barra", "display") === "flex", "manca display: flex");
check("space-between", css(".barra", "justify-content") === "space-between", "manca justify-content: space-between");
check("gap 12px", css(".barra", "column-gap") === "12px", "manca gap: 12px");
check("padding 8px", css(".barra", "padding-top") === "8px" && css(".barra", "padding-left") === "8px", "manca padding: 8px");
const b = all(".barra button").map((x) => x.getBoundingClientRect());
check("pulsanti sulla stessa riga", b.length === 3 && b[0].top === b[2].top && b[0].left < b[1].left, "i pulsanti devono stare in riga");
```

# Suggerimenti
1. La prima proprietà è `display: flex;`.
2. Le altre: `justify-content: space-between;`, `gap: 12px;` e `padding: 8px;`.

# Soluzione
```html
<style>
  .barra {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    padding: 8px;
  }
  .barra button { font-size: 16px; }
</style>
<div class="barra">
  <button>Gioca</button>
  <button>Opzioni</button>
  <button>Esci</button>
</div>
```
