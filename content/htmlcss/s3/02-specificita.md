---
title: Cascata e specificità
type: bug
xp: 30
---

# Spiegazione
Quando più regole colpiscono lo stesso elemento, vince:

1. quella con `!important` (da usare pochissimo!)
2. quella con la **specificità** più alta: stili in linea > `#id` > `.classe`, `[attributo]`, `:pseudo-classe` > `tag`
3. a parità di specificità, quella scritta **per ultima**

La specificità si conta come (id, classi, tag): `#menu a` = (1, 0, 1) batte `.menu a.attivo` = (0, 2, 1).

Alcune proprietà (come `color` e `font-family`) si **ereditano** dai genitori; altre (come `border` e `padding`) no. Con `inherit` forzi l'eredità.

# Esempio
```css
p { color: black; }
.nota { color: blue; }      /* vince sulla regola p: una classe batte un tag */
p.nota { color: green; }    /* vince su .nota: classe + tag */
```

# Esercizio
Il pulsante con classe `pericolo` dovrebbe essere **rosso** con testo **bianco**, ma resta del colore normale. Correggi il CSS **senza usare `!important` e senza toccare l'HTML**.

# Codice
```html
<style>
  #barra button { background-color: rgb(0, 128, 0); color: rgb(0, 0, 0); }
  .pericolo { background-color: rgb(255, 0, 0); color: rgb(255, 255, 255); }
</style>
<div id="barra">
  <button>Salva</button>
  <button class="pericolo">Elimina</button>
</div>
```

# Test
```javascript
const regole = [...document.styleSheets].flatMap((s) => [...s.cssRules]).map((r) => r.cssText).join(" ");
check("niente !important", !/!important/.test(regole), "non usare !important");
check("pericolo rosso", css(".pericolo", "background-color") === "rgb(255, 0, 0)", "il pulsante .pericolo deve essere rosso");
check("testo bianco", css(".pericolo", "color") === "rgb(255, 255, 255)", "il testo del pulsante .pericolo deve essere bianco");
check("l'altro resta verde", css("#barra button:first-child", "background-color") === "rgb(0, 128, 0)", "il pulsante Salva deve restare verde");
```

# Suggerimenti
1. `#barra button` ha specificità (1, 0, 1), molto più di `.pericolo` (0, 1, 0).
2. Aumenta la specificità della seconda regola, ad esempio con `#barra .pericolo` o `#barra button.pericolo`.

# Soluzione
```html
<style>
  #barra button { background-color: rgb(0, 128, 0); color: rgb(0, 0, 0); }
  #barra button.pericolo { background-color: rgb(255, 0, 0); color: rgb(255, 255, 255); }
</style>
<div id="barra">
  <button>Salva</button>
  <button class="pericolo">Elimina</button>
</div>
```
