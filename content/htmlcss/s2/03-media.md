---
title: Immagini e contenuti multimediali
type: bug
xp: 25
---

# Spiegazione
Le **immagini** si inseriscono con `<img>`, che non ha tag di chiusura:

```html
<img src="drago.png" alt="Un drago verde che sputa fuoco" width="200" height="150">
```

- `src` è l'indirizzo dell'immagine
- `alt` è il testo alternativo: **obbligatorio** per l'accessibilità (lettori di schermo) e mostrato se l'immagine non si carica. Per immagini solo decorative si usa `alt=""`
- `width` e `height` evitano che la pagina "salti" durante il caricamento

Con `<figure>` e `<figcaption>` si dà una didascalia. Esistono anche `<video controls>` e `<audio controls>`.

In questa anteprima isolata le immagini esterne sono bloccate: si possono usare solo immagini scritte nella pagina stessa (`data:`).

# Esempio
```html
<figure>
  <img src="mappa.png" alt="Mappa del regno">
  <figcaption>La mappa del regno di Pixelia</figcaption>
</figure>
```

# Esercizio
La galleria ha diversi errori di accessibilità e struttura: correggili tutti. Ogni immagine deve avere un testo alternativo non vuoto, e ogni figura deve avere la sua didascalia **dentro** il `<figure>`.

# Codice
```html
<figure>
  <img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" width="64" height="64">
  <figcaption>Il castello</figcaption>
</figure>
<figure>
  <img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt="" width="64" height="64">
</figure>
<figcaption>La foresta</figcaption>
```

# Test
```javascript
const imgs = all("figure img");
check("due immagini", imgs.length === 2, "servono 2 immagini dentro le figure");
check("testo alternativo", imgs.every((i) => (i.getAttribute("alt") || "").trim().length > 0), "ogni immagine deve avere un attributo alt descrittivo");
check("didascalie", all("figure").every((f) => f.querySelector("figcaption")), "ogni <figure> deve contenere la sua <figcaption>");
check("nessuna didascalia fuori posto", all("body > figcaption").length === 0, "le <figcaption> devono stare dentro <figure>");
```

# Suggerimenti
1. La prima immagine non ha proprio l'attributo `alt`; la seconda lo ha vuoto.
2. La seconda `<figcaption>` è finita fuori dal `</figure>`: spostala dentro.

# Soluzione
```html
<figure>
  <img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt="Il castello del re" width="64" height="64">
  <figcaption>Il castello</figcaption>
</figure>
<figure>
  <img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt="Gli alberi della foresta" width="64" height="64">
  <figcaption>La foresta</figcaption>
</figure>
```
