---
title: "Altrimenti: else"
type: code
xp: 25
---

# Spiegazione
`else` indica cosa fare se la condizione è falsa. Viene eseguito **uno solo** dei due blocchi.

```javascript
function parita(n) {
  if (n % 2 === 0) {
    return "pari";
  } else {
    return "dispari";
  }
}
```

(`function` e `return` li vedrai bene più avanti: per ora basta completare il corpo.)

# Esempio
```javascript
const eta = 15;
if (eta >= 18) {
  console.log("maggiorenne");
} else {
  console.log("minorenne");
}
```

# Esercizio
Completa `segno(n)`: restituisce `"positivo"` se n è maggiore di 0, altrimenti `"non positivo"`.

# Codice
```javascript
function segno(n) {
  // scrivi qui
}
```

# Test
```javascript
eq("5", segno(5), "positivo");
eq("-2", segno(-2), "non positivo");
eq("0", segno(0), "non positivo");
```

# Suggerimenti
1. La condizione è `n > 0`.
2. Nei due blocchi usa `return "positivo";` e `return "non positivo";`.

# Soluzione
```javascript
function segno(n) {
  if (n > 0) {
    return "positivo";
  } else {
    return "non positivo";
  }
}
```
