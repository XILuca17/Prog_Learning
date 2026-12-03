---
title: "Riassumere: reduce"
type: code
xp: 25
---

# Spiegazione
`reduce` riduce un array a **un solo valore**, portandosi dietro un accumulatore:

```javascript
[1, 2, 3].reduce((somma, n) => somma + n, 0);   // 6
```

Il secondo argomento (`0`) è il valore iniziale dell'accumulatore.

# Esempio
```javascript
const n = [2, 3, 4];
console.log(n.reduce((p, x) => p * x, 1));
```

# Esercizio
Definisci `totaleCarrello(prezzi)` con `reduce`: la somma dei prezzi (0 se l'array è vuoto).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("somma", totaleCarrello([5, 10, 2.5]), 17.5);
eq("vuoto", totaleCarrello([]), 0);
```

# Suggerimenti
1. `prezzi.reduce((s, p) => s + p, 0)`
2. Il valore iniziale 0 serve anche per l'array vuoto.

# Soluzione
```javascript
function totaleCarrello(prezzi) {
  return prezzi.reduce((s, p) => s + p, 0);
}
```
