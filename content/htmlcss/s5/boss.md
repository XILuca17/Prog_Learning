---
title: "Boss: il pittore del castello"
type: boss
xp: 120
---

# Spiegazione
Il boss vuole un castello dipinto con cura.

# Esempio
```html
<!-- scrivi qui -->
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```html
<style>
  /* scrivi qui */
</style>

<h1 id="stemma">Castello di Bit</h1>
<div class="torri"><a href="#nord">Torre nord</a> <a href="#sud">Torre sud</a></div>
<p class="segreto">Passaggio nascosto</p>
```

# Fase 1
Rendi il corpo della pagina (`body`) con sfondo `#1a1a2e` e testo `#eeeeee`.

# Test 1
```javascript
check("sfondo", css("body", "background-color") === "rgb(26, 26, 46)", "body: background-color #1a1a2e");
check("testo", css("body", "color") === "rgb(238, 238, 238)", "body: color #eeeeee");
```

# Suggerimenti 1
1. Selettore `body`.
2. Due dichiarazioni.

# Fase 2
Il titolo `#stemma` deve essere `gold`, `36px` e centrato.

# Test 2
```javascript
check("oro", css("#stemma", "color") === "rgb(255, 215, 0)", "color: gold");
check("36px", css("#stemma", "font-size") === "36px", "font-size: 36px");
check("centro", css("#stemma", "text-align") === "center", "text-align: center");
```

# Suggerimenti 2
1. `#stemma { ... }`
2. Tre dichiarazioni.

# Fase 3
I link dentro `.torri` devono essere `tomato` e in grassetto, mentre gli elementi `.segreto` (ovunque) devono avere lo sfondo `black`.

# Test 3
```javascript
check("link torri", all(".torri a").every((a) => getComputedStyle(a).color === "rgb(255, 99, 71)" && Number(getComputedStyle(a).fontWeight) >= 700), "link in .torri: tomato e bold");
check("segreto", all(".segreto").every((e) => getComputedStyle(e).backgroundColor === "rgb(0, 0, 0)"), ".segreto con sfondo black");
```

# Suggerimenti 3
1. `.torri a { color: tomato; font-weight: bold; }`
2. `.segreto { background-color: black; }`

# Suggerimenti
1. Selettore `body`.
2. Due dichiarazioni.

# Soluzione
```html
<style>
  body {
    background-color: #1a1a2e;
    color: #eeeeee;
  }
  
  #stemma {
    color: gold;
    font-size: 36px;
    text-align: center;
  }
  
  .torri a {
    color: tomato;
    font-weight: bold;
  }
  
  .segreto {
    background-color: black;
  }
</style>

<h1 id="stemma">Castello di Bit</h1>
<div class="torri"><a href="#nord">Torre nord</a> <a href="#sud">Torre sud</a></div>
<p class="segreto">Passaggio nascosto</p>
```
