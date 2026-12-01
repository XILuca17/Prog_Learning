---
title: Posizionamento
type: order
xp: 30
---

# Spiegazione
La proprietà `position` decide come si posiziona un elemento:

- `static` (predefinito): nel normale flusso della pagina
- `relative`: nel flusso, ma spostabile con `top`/`left`; soprattutto fa da **riferimento** per i figli `absolute`
- `absolute`: tolto dal flusso, posizionato rispetto al più vicino antenato non-static
- `fixed`: rispetto alla finestra (resta fermo quando scorri)
- `sticky`: normale finché non raggiunge una certa posizione, poi resta "appiccicato"

`z-index` decide chi sta sopra quando gli elementi si sovrappongono.

# Esempio
```css
.carta { position: relative; }
.carta .etichetta { position: absolute; top: 8px; right: 8px; }   /* nell'angolo della carta */
```

# Esercizio
Riordina le righe del CSS: la `.carta` è il riferimento (relative, 200×100), il `.bollino` sta nell'angolo in alto a destra della carta (absolute, a 10px dai bordi) e sopra agli altri elementi.

# Codice
```html
<style>
  .carta {
    position: relative;
    width: 200px;
    height: 100px;
  }
  .bollino {
    position: absolute;
    top: 10px;
    right: 10px;
    z-index: 2;
  }
</style>
<div class="carta"><span class="bollino">NUOVO</span></div>
```

# Test
```javascript
const c = el(".carta").getBoundingClientRect();
const b = el(".bollino").getBoundingClientRect();
check("carta relative", css(".carta", "position") === "relative", ".carta deve essere position: relative");
check("bollino absolute", css(".bollino", "position") === "absolute", ".bollino deve essere position: absolute");
check("in alto", Math.round(b.top - c.top) === 10, "il bollino deve stare a 10px dal bordo superiore della carta");
check("a destra", Math.round(c.right - b.right) === 10, "il bollino deve stare a 10px dal bordo destro della carta");
check("sopra", css(".bollino", "z-index") === "2", "il bollino deve avere z-index: 2");
```

# Suggerimenti
1. Il `<style>` contiene due regole: prima `.carta`, poi `.bollino`.
2. Ogni regola si apre con il selettore e la `{` e si chiude con `}`.
3. L'HTML viene dopo `</style>`.

# Soluzione
```html
<style>
  .carta {
    position: relative;
    width: 200px;
    height: 100px;
  }
  .bollino {
    position: absolute;
    top: 10px;
    right: 10px;
    z-index: 2;
  }
</style>
<div class="carta"><span class="bollino">NUOVO</span></div>
```
