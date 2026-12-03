---
title: "Immagini con didascalia"
type: code
xp: 25
---

# Spiegazione
`<figure>` raggruppa un'immagine (o un grafico, un codice…) con la sua didascalia `<figcaption>`:

```html
<figure>
  <img src="castello.png" alt="Castello su una collina al tramonto">
  <figcaption>Il castello di Bit nel 1200.</figcaption>
</figure>
```

# Esempio
```html
<figure>
  <img src="drago.png" alt="Drago verde addormentato">
  <figcaption>Il drago della valle.</figcaption>
</figure>
```

# Esercizio
Crea una `<figure>` con un'immagine `mappa.png` (con `alt` descrittivo di almeno 10 caratteri) e la didascalia `Mappa del regno`.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
const i = el("figure img");
check("immagine", i && i.getAttribute("src") === "mappa.png", "img mappa.png dentro <figure>");
check("alt", i && (i.getAttribute("alt") || "").length >= 10, "alt descrittivo");
check("didascalia", text("figure figcaption") === "Mappa del regno", "figcaption: Mappa del regno");
```

# Suggerimenti
1. `<figure>` contiene `<img>` e `<figcaption>`.
2. L'alt descrive l'immagine, la didascalia la commenta.

# Soluzione
```html
<figure>
  <img src="mappa.png" alt="Mappa del regno con fiumi e castelli">
  <figcaption>Mappa del regno</figcaption>
</figure>
```
