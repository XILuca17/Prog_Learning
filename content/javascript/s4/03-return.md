---
title: "Restituire un valore: return"
type: code
xp: 25
---

# Spiegazione
`return` **restituisce** un valore a chi ha chiamato la funzione, che può usarlo nei calcoli. Dopo `return` la funzione termina.

```javascript
function doppio(n) {
  return n * 2;
}
const x = doppio(5) + 1;   // 11
```

# Esempio
```javascript
function area(base, altezza) {
  return base * altezza;
}
console.log(area(3, 4));
```

# Esercizio
Definisci `media(a, b)` che **restituisce** la media dei due numeri.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("4 e 6", media(4, 6), 5);
eq("1 e 2", media(1, 2), 1.5);
```

# Suggerimenti
1. Attento alle parentesi: prima la somma.
2. `return (a + b) / 2;`

# Soluzione
```javascript
function media(a, b) {
  return (a + b) / 2;
}
```
