---
title: "Un ciclo dentro l'altro"
type: code
xp: 25
---

# Spiegazione
Per ogni giro del ciclo esterno, quello interno fa **tutti** i suoi giri:

```javascript
for (let r = 0; r < 2; r++) {
  for (let c = 0; c < 3; c++) {
    console.log(r, c);
  }
}
```

Per aggiungere a un array: `risultati.push(valore)`.

# Esempio
```javascript
for (let i = 1; i <= 2; i++) {
  for (let j = 1; j <= 2; j++) {
    console.log(i * j);
  }
}
```

# Esercizio
Completa `tabellina(n)`: un array con i prodotti `i * j` per `i` e `j` da 1 a n (prima tutti quelli con i = 1, poi i = 2…).

# Codice
```javascript
function tabellina(n) {
  // scrivi qui
}
```

# Test
```javascript
eq("n = 2", tabellina(2), [1, 2, 2, 4]);
eq("n = 3", tabellina(3).length, 9);
```

# Suggerimenti
1. Parti da `const risultati = [];`.
2. Due `for` annidati con `risultati.push(i * j);`.

# Soluzione
```javascript
function tabellina(n) {
  const risultati = [];
  for (let i = 1; i <= n; i++) {
    for (let j = 1; j <= n; j++) {
      risultati.push(i * j);
    }
  }
  return risultati;
}
```
