---
title: "Etichette invisibili: aria-label"
type: code
xp: 25
---

# Spiegazione
Un pulsante con solo un'icona o un simbolo non dice nulla a chi usa un lettore di schermo. `aria-label` gli dà un **nome** letto ad alta voce:

```html
<button type="button" aria-label="Chiudi">✕</button>
```

Le immagini solo decorative hanno `alt=""` (vuoto): così vengono ignorate.

# Esempio
```html
<button type="button" aria-label="Aumenta volume">🔊</button>
```

# Esercizio
Crea tre pulsanti con le icone `◀`, `▶` e `⏸` con `aria-label` rispettivamente `Indietro`, `Avanti` e `Pausa`, e un'immagine decorativa `bordo.png` con `alt` vuoto.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
const b = all("button");
check("tre pulsanti", b.length === 3, "servono 3 <button>");
check("nomi", b.map((x) => x.getAttribute("aria-label")).join(",") === "Indietro,Avanti,Pausa", "aria-label: Indietro, Avanti, Pausa");
const i = el("img[src='bordo.png']");
check("decorativa", i && i.hasAttribute("alt") && i.getAttribute("alt") === "", "l'immagine decorativa ha alt=\"\"");
```

# Suggerimenti
1. `<button type="button" aria-label="Indietro">◀</button>`
2. `alt=""` va scritto, vuoto.

# Soluzione
```html
<button type="button" aria-label="Indietro">◀</button>
<button type="button" aria-label="Avanti">▶</button>
<button type="button" aria-label="Pausa">⏸</button>
<img src="bordo.png" alt="">
```
