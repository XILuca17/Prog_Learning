---
title: Responsive design
type: bug
xp: 30
---

# Spiegazione
Una pagina **responsive** si adatta a tutti gli schermi. Lo strumento principale sono le **media query**:

```css
.colonne { display: grid; grid-template-columns: 1fr; }   /* telefono: una colonna */

@media (min-width: 700px) {                               /* da 700px in su */
  .colonne { grid-template-columns: 1fr 1fr; }
}
```

Buone pratiche:

- si parte dal telefono e si aggiunge per gli schermi grandi (**mobile first**)
- `max-width: 100%` sulle immagini, mai larghezze fisse enormi
- unità relative (`rem`, `%`, `fr`) e funzioni come `clamp(1rem, 2vw, 2rem)`
- il meta viewport nella `<head>`

L'anteprima dei test di questa app è larga **800px**.

# Esempio
```css
h1 { font-size: clamp(1.5rem, 4vw, 3rem); }
@media (max-width: 600px) { nav { display: none; } }
```

# Esercizio
La pagina dovrebbe mostrare **una colonna** sugli schermi piccoli e **tre colonne** da 700px in su, con l'immagine che non supera mai la larghezza del suo contenitore. Nell'anteprima (800px) le colonne restano una sola: trova i bug.

# Codice
```html
<style>
  .schede { display: grid; grid-template-columns: 1fr; gap: 8px; }
  @media (max-width: 700px) {
    .schede { grid-template-columns: repeat(3, 1fr); }
  }
  .schede img { width: 1200px; }
</style>
<div class="schede">
  <div><img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt="segnaposto"></div>
  <div>B</div><div>C</div>
</div>
```

# Test
```javascript
const cols = css(".schede", "grid-template-columns").split(" ").length;
check("tre colonne a 800px", cols === 3, "a 800px di larghezza ci devono essere 3 colonne");
const img = el(".schede img").getBoundingClientRect();
const box = el(".schede > div").getBoundingClientRect();
check("immagine contenuta", img.width <= box.width + 0.5, "l'immagine non deve superare il suo contenitore (max-width: 100%)");
```

# Suggerimenti
1. "Da 700px in su" si scrive `min-width`, non `max-width`.
2. Togli la larghezza fissa dell'immagine e usa `max-width: 100%`.

# Soluzione
```html
<style>
  .schede { display: grid; grid-template-columns: 1fr; gap: 8px; }
  @media (min-width: 700px) {
    .schede { grid-template-columns: repeat(3, 1fr); }
  }
  .schede img { max-width: 100%; }
</style>
<div class="schede">
  <div><img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt="segnaposto"></div>
  <div>B</div><div>C</div>
</div>
```
