---
title: "Selettori discendenti e gruppi"
type: code
xp: 25
---

# Spiegazione
- `nav a` (con uno **spazio**): i link **dentro** un `nav`
- `h1, h2` (con la **virgola**): la stessa regola per più selettori

```css
footer p { font-size: 12px; }
h1, h2 { color: teal; }
```

# Esempio
```html
<style>
  nav a {
    color: orange;
  }
</style>

<nav><a href="#">Menu</a></nav>
<a href="#">Altro</a>
```

# Esercizio
Colora di `orange` solo i link dentro `.menu`, e dai `font-family: monospace` sia agli `h1` che agli `h2` con un'unica regola.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<h1>Gioco</h1>
<div class="menu"><a href="#a">Start</a> <a href="#b">Opzioni</a></div>
<h2>Crediti</h2>
<a href="#c">Esterno</a>
```

# Test
```javascript
check("link del menu", all(".menu a").every((a) => getComputedStyle(a).color === "rgb(255, 165, 0)"), "i link in .menu sono orange");
check("link esterno", getComputedStyle(all("a")[2]).color !== "rgb(255, 165, 0)", "il link fuori dal menu non cambia");
check("titoli", /monospace/.test(css("h1", "font-family")) && /monospace/.test(css("h2", "font-family")), "h1 e h2 in monospace");
```

# Suggerimenti
1. `.menu a` (con lo spazio).
2. `h1, h2 { ... }` (con la virgola).

# Soluzione
```html
<style>
  .menu a {
    color: orange;
  }
  
  h1, h2 {
    font-family: monospace;
  }
</style>

<h1>Gioco</h1>
<div class="menu"><a href="#a">Start</a> <a href="#b">Opzioni</a></div>
<h2>Crediti</h2>
<a href="#c">Esterno</a>
```
