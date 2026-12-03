---
title: "Ordinare: sort"
type: code
xp: 25
---

# Spiegazione
`sort` ordina l'array **stesso**. Attenzione: senza argomenti ordina come testo (`[10, 9]` resta `[10, 9]`)! Per i numeri si passa una funzione di confronto:

```javascript
[10, 9, 1].sort((a, b) => a - b);   // [1, 9, 10]  crescente
[10, 9, 1].sort((a, b) => b - a);   // [10, 9, 1]  decrescente
```

Per non toccare l'originale: `[...arr].sort(...)` (una copia).

# Esempio
```javascript
const n = [5, 20, 3];
console.log([...n].sort((a, b) => a - b).join(" "));
```

# Esercizio
Definisci `podio(punteggi)`: i 3 punteggi più alti, dal più alto, **senza modificare** l'array originale.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
const p = [40, 90, 10, 70, 85];
eq("podio", podio(p), [90, 85, 70]);
eq("originale intatto", p, [40, 90, 10, 70, 85]);
```

# Suggerimenti
1. Copia con `[...punteggi]`, ordina con `(a, b) => b - a`.
2. Poi i primi 3 con `slice(0, 3)`.

# Soluzione
```javascript
function podio(punteggi) {
  return [...punteggi].sort((a, b) => b - a).slice(0, 3);
}
```
