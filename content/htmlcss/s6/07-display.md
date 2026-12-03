---
title: "Blocchi, in linea, nascosti: display"
type: code
xp: 25
---

# Spiegazione
`display` decide come si comporta la scatola:

- `block`: occupa tutta la riga (come `div`, `p`)
- `inline`: sta dentro la riga, ignora width/height (come `span`, `a`)
- `inline-block`: sta nella riga ma accetta width/height
- `none`: l'elemento **sparisce**

# Esempio
```html
<style>
  .etichetta {
    display: inline-block;
    width: 60px;
  }
</style>

<span class="etichetta">Nuovo</span>
```

# Esercizio
Nascondi gli elementi `.spoiler` e rendi i link di `.schede` degli `inline-block` larghi `100px`.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<p class="spoiler">Il boss è il maggiordomo!</p>
<div class="schede"><a href="#1">Uno</a><a href="#2">Due</a></div>
```

# Test
```javascript
check("spoiler nascosto", css(".spoiler", "display") === "none", ".spoiler con display: none");
check("schede", all(".schede a").every((a) => getComputedStyle(a).display === "inline-block" && Math.round(a.getBoundingClientRect().width) === 100), "link in .schede: inline-block larghi 100px");
```

# Suggerimenti
1. `.spoiler { display: none; }`
2. `.schede a { display: inline-block; width: 100px; }`

# Soluzione
```html
<style>
  .spoiler {
    display: none;
  }
  
  .schede a {
    display: inline-block;
    width: 100px;
  }
</style>

<p class="spoiler">Il boss è il maggiordomo!</p>
<div class="schede"><a href="#1">Uno</a><a href="#2">Due</a></div>
```
