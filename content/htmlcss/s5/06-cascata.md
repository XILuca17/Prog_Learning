---
title: "Più regole: la cascata"
type: code
xp: 25
---

# Spiegazione
Se più regole colpiscono lo stesso elemento:

1. vince la più **specifica**: id > classe > tag
2. a parità, vince quella scritta **dopo**

```css
p { color: gray; }          /* tutti i paragrafi */
.nota { color: blue; }      /* più specifica: vince sui p con class="nota" */
```

# Esempio
```html
<style>
  p {
    color: gray;
  }
  .nota {
    color: blue;
  }
</style>

<p>Normale</p>
<p class="nota">Nota</p>
```

# Esercizio
Fai in modo che tutti i paragrafi siano `gray`, ma quelli con classe `.speciale` siano `crimson`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<p>Uno</p>
<p class="speciale">Due</p>
<p>Tre</p>
```

# Test
```javascript
const p = all("p").map((x) => getComputedStyle(x).color);
check("normali grigi", p[0] === "rgb(128, 128, 128)" && p[2] === "rgb(128, 128, 128)", "i paragrafi normali sono gray");
check("speciale", p[1] === "rgb(220, 20, 60)", "il .speciale è crimson");
```

# Suggerimenti
1. Una regola per `p` e una per `.speciale`.
2. La classe è più specifica del tag: vince lei.

# Soluzione
```html
<style>
  p {
    color: gray;
  }
  
  .speciale {
    color: crimson;
  }
</style>

<p>Uno</p>
<p class="speciale">Due</p>
<p>Tre</p>
```
