---
title: "Modificare e cercare"
type: code
xp: 25
---

# Spiegazione
Si modifica un elemento assegnando a una posizione; `includes` dice se un valore c'è:

```javascript
const vite = [3, 3, 3];
vite[1] = 2;              // [3, 2, 3]
vite.includes(2);         // true
vite.indexOf(2);          // 1
```

# Esempio
```javascript
const punti = [10, 20, 30];
punti[0] += 5;
console.log(punti[0], punti.includes(20));
```

# Esercizio
Definisci `colpisci(vite, i)`: toglie 1 alla vita in posizione `i` (senza scendere sotto 0) e restituisce l'array.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("colpo", colpisci([3, 3, 3], 1), [3, 2, 3]);
eq("già a zero", colpisci([0, 1], 0), [0, 1]);
```

# Suggerimenti
1. `vite[i] -= 1` toglie una vita.
2. Prima controlla `if (vite[i] > 0)`.

# Soluzione
```javascript
function colpisci(vite, i) {
  if (vite[i] > 0) vite[i] -= 1;
  return vite;
}
```
