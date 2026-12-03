---
title: "Selettore di classe"
type: code
xp: 25
---

# Spiegazione
Per colpire solo alcuni elementi si usa la loro **classe**, con un punto davanti:

```css
.avviso {
  color: orange;
}
```

Si applica a tutti gli elementi con `class="avviso"`, di qualsiasi tag.

# Esempio
```html
<style>
  .raro {
    color: purple;
  }
</style>

<p class="raro">Gemma</p>
<p>Sasso</p>
```

# Esercizio
Colora di `red` solo gli elementi con classe `pericolo`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<p class="pericolo">Lava!</p>
<p>Erba</p>
<li class="pericolo">Spine</li>
```

# Test
```javascript
check("pericoli rossi", all(".pericolo").every((e) => getComputedStyle(e).color === "rgb(255, 0, 0)"), "gli elementi .pericolo devono essere rossi");
check("erba non rossa", getComputedStyle(all("p")[1]).color !== "rgb(255, 0, 0)", "gli altri elementi non cambiano");
```

# Suggerimenti
1. Il selettore di classe inizia con il punto: `.pericolo`.
2. `.pericolo { color: red; }`

# Soluzione
```html
<style>
  .pericolo {
    color: red;
  }
</style>

<p class="pericolo">Lava!</p>
<p>Erba</p>
<li class="pericolo">Spine</li>
```
