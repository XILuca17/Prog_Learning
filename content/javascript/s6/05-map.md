---
title: "Trasformare: map"
type: code
xp: 25
---

# Spiegazione
`map` crea un **nuovo array** applicando una funzione a ogni elemento:

```javascript
[1, 2, 3].map((n) => n * 10);       // [10, 20, 30]
["a", "b"].map((s) => s.toUpperCase());
```

# Esempio
```javascript
const prezzi = [10, 20];
console.log(prezzi.map((p) => p * 2).join(" "));
```

# Esercizio
Definisci `lunghezze(parole)` con `map`: l'array delle lunghezze delle parole.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("lunghezze", lunghezze(["re", "drago", "elfo"]), [2, 5, 4]);
```

# Suggerimenti
1. `parole.map((p) => ...)`
2. La lunghezza è `p.length`.

# Soluzione
```javascript
function lunghezze(parole) {
  return parole.map((p) => p.length);
}
```
