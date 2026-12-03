---
title: "Collegamenti: a e href"
type: code
xp: 25
---

# Spiegazione
Un **link** si crea con `<a>`. L'indirizzo va nell'**attributo** `href`, scritto dentro il tag di apertura:

```html
<a href="https://example.com">Visita il sito</a>
```

Gli attributi hanno la forma `nome="valore"`. Con `href="#fondo"` il link porta a un elemento della stessa pagina con `id="fondo"`.

# Esempio
```html
<p>Leggi le <a href="regole.html">regole del gioco</a>.</p>
```

# Esercizio
Crea un link con testo `Documentazione` che porta a `https://developer.mozilla.org`.

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
const a = el("a");
check("link", a !== null, "serve un tag <a>");
check("indirizzo", a && a.getAttribute("href") === "https://developer.mozilla.org", "href deve essere https://developer.mozilla.org");
check("testo", text("a") === "Documentazione", "il testo del link: Documentazione");
```

# Suggerimenti
1. `<a href="...">testo</a>`
2. L'indirizzo va tra virgolette nell'attributo `href`.

# Soluzione
```html
<a href="https://developer.mozilla.org">Documentazione</a>
```
