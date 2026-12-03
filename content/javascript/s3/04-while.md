---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
`while (condizione)` ripete il blocco **finché** la condizione è vera. Qualcosa nel blocco deve farla diventare falsa!

```javascript
let vite = 3;
while (vite > 0) {
  vite--;
}
```

# Esempio
```javascript
let n = 1;
while (n < 100) {
  n *= 2;
}
console.log(n);
```

# Esercizio
Completa `anniPerRaddoppio(soldi)`: ogni anno i soldi crescono del 10% (`soldi *= 1.1`). Restituisci quanti anni servono per arrivare **almeno al doppio** della cifra iniziale.

# Codice
```javascript
function anniPerRaddoppio(soldi) {
  // scrivi qui
}
```

# Test
```javascript
eq("da 100", anniPerRaddoppio(100), 8);
eq("da 1", anniPerRaddoppio(1), 8);
```

# Suggerimenti
1. Salva prima l'obiettivo: `const obiettivo = soldi * 2;`.
2. Nel `while` fai crescere i soldi e conta gli anni.

# Soluzione
```javascript
function anniPerRaddoppio(soldi) {
  const obiettivo = soldi * 2;
  let anni = 0;
  while (soldi < obiettivo) {
    soldi *= 1.1;
    anni++;
  }
  return anni;
}
```
