---
title: "Immagini: img e alt"
type: code
xp: 25
---

# Spiegazione
Un'immagine si inserisce con `<img>`, che **non ha chiusura**. Servono due attributi:

- `src`: dove si trova l'immagine
- `alt`: una descrizione del contenuto, letta da chi non vede l'immagine (e mostrata se non si carica)

```html
<img src="drago.png" alt="Un drago rosso che sputa fuoco">
```

# Esempio
```html
<img src="mappa.png" alt="Mappa del regno con tre castelli">
```

# Esercizio
Inserisci un'immagine con `src="eroe.png"` e una descrizione `alt` di almeno 10 caratteri.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
const i = el("img");
check("immagine", i !== null, "serve un tag <img>");
check("src", i && i.getAttribute("src") === "eroe.png", "src deve essere eroe.png");
check("alt descrittivo", i && (i.getAttribute("alt") || "").trim().length >= 10, "alt deve descrivere l'immagine (almeno 10 caratteri)");
```

# Suggerimenti
1. `<img src="eroe.png" alt="...">`
2. Descrivi cosa si vede, ad esempio "Eroe con spada e mantello".

# Soluzione
```html
<img src="eroe.png" alt="Eroe con spada e mantello blu">
```
