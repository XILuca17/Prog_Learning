---
title: Accessibilità
type: order
xp: 30
---

# Spiegazione
Una pagina **accessibile** si può usare anche con un lettore di schermo, solo con la tastiera o con la vista ridotta. Le regole d'oro:

- usa il tag giusto: `<button>` per le azioni, `<a>` per i collegamenti, `<nav>`, `<main>`, titoli `h1`…`h6` in ordine
- ogni immagine ha un `alt`, ogni campo una `<label>`
- `lang="it"` sull'`<html>` per la pronuncia corretta
- gli attributi **ARIA** aiutano quando l'HTML non basta: `aria-label` dà un nome a un elemento senza testo, `aria-expanded` dice se un menu è aperto, `aria-live` annuncia i cambiamenti
- contrasto dei colori sufficiente e focus visibile

La prima regola di ARIA: se esiste un tag HTML adatto, usa quello invece di ARIA.

# Esempio
```html
<button aria-label="Chiudi">✕</button>
<nav aria-label="Menu principale">...</nav>
```

# Esercizio
Riordina le righe per ottenere un menu accessibile: un `<nav>` con nome, un pulsante che apre il menu (con `aria-expanded` e `aria-controls`) e la lista dei link.

# Codice
```html
<nav aria-label="Menu principale">
  <button aria-expanded="false" aria-controls="voci">Menu</button>
  <ul id="voci">
    <li><a href="#home">Home</a></li>
    <li><a href="#livelli">Livelli</a></li>
  </ul>
</nav>
```

# Test
```javascript
check("nav con nome", el("nav") && el("nav").getAttribute("aria-label") === "Menu principale", "il <nav> deve avere aria-label=\"Menu principale\"");
const b = el("nav > button");
check("pulsante nel nav", b !== null, "il pulsante deve stare direttamente dentro il nav");
check("aria-controls", b && b.getAttribute("aria-controls") === "voci" && el("#voci") !== null, "il pulsante deve controllare la lista con id=\"voci\"");
check("ordine", b && b.nextElementSibling && b.nextElementSibling.id === "voci", "la lista deve venire subito dopo il pulsante");
check("link", all("#voci > li > a").length === 2, "servono due link dentro le voci");
```

# Suggerimenti
1. `<nav>` apre e `</nav>` chiude tutto il menu.
2. Il pulsante viene prima della lista che controlla.
3. Dentro `<ul>` ci sono le due voci `<li>`, poi `</ul>`.

# Soluzione
```html
<nav aria-label="Menu principale">
  <button aria-expanded="false" aria-controls="voci">Menu</button>
  <ul id="voci">
    <li><a href="#home">Home</a></li>
    <li><a href="#livelli">Livelli</a></li>
  </ul>
</nav>
```
