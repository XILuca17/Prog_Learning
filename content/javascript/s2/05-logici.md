---
title: "Combinare condizioni: && || !"
type: code
xp: 25
---

# Spiegazione
- `a && b` (e): vero se **entrambe** sono vere
- `a || b` (o): vero se **almeno una** è vera
- `!a` (non): rovescia il valore

```javascript
if (oro >= 50 && livello >= 3) {
  console.log("Puoi comprare la spada");
}
```

# Esempio
```javascript
const pioggia = false;
const ombrello = true;
console.log(!pioggia || ombrello);
```

# Esercizio
Completa `puoEntrare(eta, biglietto)`: `true` se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65.

# Codice
```javascript
function puoEntrare(eta, biglietto) {
  // scrivi qui
}
```

# Test
```javascript
eq("ragazzo con biglietto", puoEntrare(14, true), true);
eq("ragazzo senza", puoEntrare(14, false), false);
eq("bambino", puoEntrare(8, true), false);
eq("anziano", puoEntrare(70, false), true);
```

# Suggerimenti
1. Due casi uniti da `||`; il primo è un `&&`.
2. `return (eta >= 12 && biglietto) || eta >= 65;`

# Soluzione
```javascript
function puoEntrare(eta, biglietto) {
  return (eta >= 12 && biglietto) || eta >= 65;
}
```
