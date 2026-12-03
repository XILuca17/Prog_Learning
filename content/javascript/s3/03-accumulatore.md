---
title: "Sommare in un ciclo"
type: code
xp: 25
---

# Spiegazione
Un **accumulatore** è una variabile che parte da 0 e cresce a ogni giro:

```javascript
let totale = 0;
for (let n = 1; n <= 3; n++) {
  totale += n;
}
console.log(totale);   // 6
```

# Esempio
```javascript
let prodotto = 1;
for (let n = 1; n <= 4; n++) {
  prodotto *= n;
}
console.log(prodotto);
```

# Esercizio
Completa `sommaFino(n)`: la somma dei numeri da 1 a n compreso, con un ciclo.

# Codice
```javascript
function sommaFino(n) {
  // scrivi qui
}
```

# Test
```javascript
eq("fino a 4", sommaFino(4), 10);
eq("fino a 100", sommaFino(100), 5050);
eq("fino a 0", sommaFino(0), 0);
```

# Suggerimenti
1. Parti da `let totale = 0;`.
2. Il ciclo va da 1 a n compreso (`i <= n`), poi `return totale;`.

# Soluzione
```javascript
function sommaFino(n) {
  let totale = 0;
  for (let i = 1; i <= n; i++) {
    totale += i;
  }
  return totale;
}
```
