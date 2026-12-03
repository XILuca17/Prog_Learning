---
title: "Posizionare: relative e absolute"
type: code
xp: 25
---

# Spiegazione
- `position: relative` sul contenitore lo rende il **riferimento**
- `position: absolute` su un figlio lo toglie dal flusso e lo piazza con `top`, `right`, `bottom`, `left` **rispetto a quel contenitore**

```css
.carta { position: relative; }
.badge { position: absolute; top: 0; right: 0; }   /* angolo in alto a destra */
```

# Esempio
```html
<style>
  .box {
    position: relative;
    height: 50px;
  }
  .x {
    position: absolute;
    top: 4px;
    right: 4px;
  }
</style>

<div class="box"><span class="x">✕</span></div>
```

# Esercizio
Metti il `.badge` nell'angolo **in alto a destra** dell'`.avatar` (alto e largo `100px`).

# Codice
```html
<style>
  .avatar {
    width: 100px;
    height: 100px;
    /* scrivi qui */
  }
</style>

<div class="avatar">
  <span class="badge">3</span>
</div>
```

# Test
```javascript
const a = el(".avatar").getBoundingClientRect();
const b = el(".badge").getBoundingClientRect();
check("absolute", css(".badge", "position") === "absolute", "il badge ha position: absolute");
check("in alto", Math.abs(b.top - a.top) <= 1, "il badge tocca il bordo superiore dell'avatar");
check("a destra", Math.abs(b.right - a.right) <= 1, "il badge tocca il bordo destro dell'avatar");
```

# Suggerimenti
1. Sull'avatar `position: relative;`.
2. Sul badge `position: absolute; top: 0; right: 0;`.

# Soluzione
```html
<style>
  .avatar {
    width: 100px;
    height: 100px;
    position: relative;
  }
  
  .badge {
    position: absolute;
    top: 0;
    right: 0;
  }
</style>

<div class="avatar">
  <span class="badge">3</span>
</div>
```
