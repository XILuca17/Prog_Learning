---
title: "Scegliere in una riga: ? :"
type: code
xp: 25
---

# Spiegazione
L'operatore **ternario** sceglie tra due valori: `condizione ? seVero : seFalso`.

```javascript
const stato = vite > 0 ? "vivo" : "sconfitto";
```

È comodo per scelte semplici; per casi complessi meglio `if`.

# Esempio
```javascript
const n = 7;
console.log(n % 2 === 0 ? "pari" : "dispari");
```

# Esercizio
Completa `etichetta(n)` con un ternario: restituisce `"uno"` se n è 1, altrimenti `"molti"`.

# Codice
```javascript
function etichetta(n) {
  // scrivi qui
}
```

# Test
```javascript
eq("1", etichetta(1), "uno");
eq("3", etichetta(3), "molti");
```

# Suggerimenti
1. `condizione ? valore1 : valore2`
2. `return n === 1 ? "uno" : "molti";`

# Soluzione
```javascript
function etichetta(n) {
  return n === 1 ? "uno" : "molti";
}
```
