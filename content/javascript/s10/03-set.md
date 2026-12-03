---
title: "Set: niente doppioni"
type: code
xp: 25
---

# Spiegazione
Un `Set` contiene valori **senza ripetizioni**:

```javascript
const s = new Set([1, 1, 2]);   // {1, 2}
s.add(3);
s.has(2);                       // true
[...s];                         // di nuovo un array
```

# Esempio
```javascript
const visti = new Set(["Roma", "Milano"]);
visti.add("Roma");
console.log(visti.size);
```

# Esercizio
Definisci `inComune(a, b)`: l'array **ordinato** (crescente) dei numeri presenti in entrambi gli array, senza doppioni.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("comuni", inComune([3, 1, 2, 2], [2, 3, 4]), [2, 3]);
eq("nessuno", inComune([1], [2]), []);
```

# Suggerimenti
1. `new Set(a)` toglie i doppioni.
2. Filtra con `sb.has(x)` e ordina con `(x, y) => x - y`.

# Soluzione
```javascript
function inComune(a, b) {
  const sb = new Set(b);
  return [...new Set(a)].filter((x) => sb.has(x)).sort((x, y) => x - y);
}
```
