---
title: "Trovare: find e some"
type: code
xp: 25
---

# Spiegazione
- `find` restituisce il **primo** elemento che soddisfa la condizione (o `undefined`)
- `some` dice se **almeno uno** la soddisfa; `every` se **tutti**

```javascript
[3, 8, 12].find((n) => n > 5);    // 8
[3, 8].some((n) => n > 5);        // true
```

# Esempio
```javascript
const eta = [12, 19, 30];
console.log(eta.find((e) => e >= 18), eta.every((e) => e > 10));
```

# Esercizio
Definisci `primoCostoso(prezzi, soglia)`: il primo prezzo **maggiore** della soglia, usando `find`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("trovato", primoCostoso([5, 50, 80], 20), 50);
eq("nessuno", primoCostoso([5], 20), undefined);
```

# Suggerimenti
1. `prezzi.find((p) => p > soglia)`
2. Se non c'è, `find` restituisce già `undefined`.

# Soluzione
```javascript
function primoCostoso(prezzi, soglia) {
  return prezzi.find((p) => p > soglia);
}
```
