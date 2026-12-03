---
title: "Funzioni come valori"
type: code
xp: 25
---

# Spiegazione
In JavaScript una funzione è un **valore**: si può passare a un'altra funzione (si chiama *callback*).

```javascript
function applica(n, f) {
  return f(n);
}
applica(5, (x) => x + 1);   // 6
```

# Esempio
```javascript
function dueVolte(f) {
  f();
  f();
}
dueVolte(() => console.log("eco"));
```

# Esercizio
Definisci `applicaATutti(numeri, f)`: restituisce un nuovo array con `f` applicata a ogni numero (usa un ciclo e `push`).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("doppi", applicaATutti([1, 2, 3], (x) => x * 2), [2, 4, 6]);
eq("vuoto", applicaATutti([], (x) => x), []);
```

# Suggerimenti
1. Scorri con `for (const n of numeri)`.
2. Aggiungi `f(n)` al nuovo array.

# Soluzione
```javascript
function applicaATutti(numeri, f) {
  const r = [];
  for (const n of numeri) r.push(f(n));
  return r;
}
```
