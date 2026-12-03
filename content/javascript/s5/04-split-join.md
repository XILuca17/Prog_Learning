---
title: "Spezzare e unire: split e join"
type: code
xp: 25
---

# Spiegazione
- `testo.split(" ")` spezza in un **array** usando il separatore
- `array.join("-")` fa il contrario

```javascript
"a b c".split(" ");        // ["a", "b", "c"]
["x", "y"].join(", ");     // "x, y"
```

# Esempio
```javascript
const parole = "il gatto nero".split(" ");
console.log(parole.length, parole.join("_"));
```

# Esercizio
Definisci `slug(titolo)`: tutto minuscolo e le parole unite da trattini (`"Il Drago Rosso"` → `"il-drago-rosso"`).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("titolo", slug("Il Drago Rosso"), "il-drago-rosso");
eq("una parola", slug("Bit"), "bit");
```

# Suggerimenti
1. Prima `toLowerCase()`, poi `split(" ")`.
2. Infine `join("-")`.

# Soluzione
```javascript
function slug(titolo) {
  return titolo.toLowerCase().split(" ").join("-");
}
```
