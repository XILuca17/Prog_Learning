---
title: "Uscire o saltare: break e continue"
type: code
xp: 25
---

# Spiegazione
- `break` **esce** subito dal ciclo
- `continue` **salta** al giro successivo

```javascript
for (let n = 0; n < 10; n++) {
  if (n === 5) break;
  if (n % 2 === 0) continue;
  console.log(n);   // 1 3
}
```

# Esempio
```javascript
for (let n = 1; n < 100; n++) {
  if (n * n > 50) {
    console.log(n);
    break;
  }
}
```

# Esercizio
Completa `primoMultiplo(numeri, k)`: il primo numero dell'array multiplo di `k`, oppure `null` se non c'è. Fermati appena lo trovi. (Un array si scorre con `numeri[i]` e `numeri.length`.)

# Codice
```javascript
function primoMultiplo(numeri, k) {
  // scrivi qui
}
```

# Test
```javascript
eq("multiplo di 7", primoMultiplo([3, 14, 21], 7), 14);
eq("nessuno", primoMultiplo([1, 2, 4], 3), null);
```

# Suggerimenti
1. Ciclo da 0 a `numeri.length - 1`.
2. Puoi anche fare `return numeri[i];` nel ciclo e `return null;` dopo.

# Soluzione
```javascript
function primoMultiplo(numeri, k) {
  let trovato = null;
  for (let i = 0; i < numeri.length; i++) {
    if (numeri[i] % k === 0) {
      trovato = numeri[i];
      break;
    }
  }
  return trovato;
}
```
