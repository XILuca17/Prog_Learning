---
title: "Funzioni freccia"
type: code
xp: 25
---

# Spiegazione
Le **arrow function** sono un modo breve di scrivere funzioni:

```javascript
const doppio = (n) => n * 2;          // return implicito
const somma = (a, b) => {
  const s = a + b;
  return s;                           // con le graffe serve return
};
```

# Esempio
```javascript
const quadrato = (x) => x * x;
console.log(quadrato(9));
```

# Esercizio
Crea l'arrow function `ipotenusa(a, b)` che restituisce `Math.sqrt(a * a + b * b)`, scritta in una sola riga.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("3 e 4", ipotenusa(3, 4), 5);
eq("5 e 12", ipotenusa(5, 12), 13);
```

# Suggerimenti
1. `const ipotenusa = (a, b) => ...;`
2. Senza graffe il valore viene restituito da solo.

# Soluzione
```javascript
const ipotenusa = (a, b) => Math.sqrt(a * a + b * b);
```
