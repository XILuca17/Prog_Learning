---
title: "Contare all'indietro e a salti"
type: code
xp: 25
---

# Spiegazione
Il passo del `for` può essere qualsiasi cosa: `i += 2` per saltare, `i--` per scendere.

```javascript
for (let i = 10; i > 0; i -= 3) {
  console.log(i);   // 10 7 4 1
}
```

# Esempio
```javascript
for (let n = 0; n <= 30; n += 10) {
  console.log(n);
}
```

# Esercizio
Stampa il conto alla rovescia `10 8 6 4 2`, un numero per riga.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("10 8 6 4 2", OUTPUT.trim().split("\n"), ["10", "8", "6", "4", "2"]);
```

# Suggerimenti
1. Parti da 10 e scendi di 2.
2. `for (let n = 10; n > 0; n -= 2)`

# Soluzione
```javascript
for (let n = 10; n > 0; n -= 2) {
  console.log(n);
}
```
