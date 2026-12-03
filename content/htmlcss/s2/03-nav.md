---
title: "Il menu: nav"
type: code
xp: 25
---

# Spiegazione
Il menu di navigazione va in `<nav>`, di solito come elenco di link:

```html
<nav>
  <ul>
    <li><a href="#home">Home</a></li>
    <li><a href="#gioca">Gioca</a></li>
  </ul>
</nav>
```

# Esempio
```html
<nav>
  <a href="#mappa">Mappa</a>
  <a href="#zaino">Zaino</a>
</nav>
```

# Esercizio
Crea un menu `<nav>` con un elenco di 3 link: `Home` (`#home`), `Livelli` (`#livelli`), `Negozio` (`#negozio`).

# Codice
```html
<!-- scrivi qui -->
```

# Test
```javascript
const link = all("nav li a");
check("tre link nel menu", link.length === 3, "servono 3 link in <li> dentro <nav>");
check("destinazioni", link.map((a) => a.getAttribute("href")).join(" ") === "#home #livelli #negozio", "gli href: #home, #livelli, #negozio");
check("testi", link.map((a) => a.textContent.trim()).join(" ") === "Home Livelli Negozio", "i testi: Home, Livelli, Negozio");
```

# Suggerimenti
1. `<nav>` → `<ul>` → `<li>` → `<a>`.
2. Ogni `<li>` contiene un link.

# Soluzione
```html
<nav>
  <ul>
    <li><a href="#home">Home</a></li>
    <li><a href="#livelli">Livelli</a></li>
    <li><a href="#negozio">Negozio</a></li>
  </ul>
</nav>
```
