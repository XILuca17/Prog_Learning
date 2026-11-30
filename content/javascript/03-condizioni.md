---
title: Scelte e confronti
type: bug
xp: 25
---

# Spiegazione
Le condizioni si scrivono con `if (...) { ... } else { ... }`.

In JavaScript esistono **due** uguaglianze:

- `===` confronta valore **e** tipo: `5 === "5"` è `false` ✅ (usala sempre)
- `==` converte i tipi prima di confrontare: `5 == "5"` è `true` (fonte di bug!)

Gli operatori logici sono `&&` (e), `||` (o), `!` (non).

# Esempio
```javascript
const eta = 20;
if (eta >= 18 && eta < 65) {
  console.log("adulto");
} else {
  console.log("non adulto");
}
```

# Esercizio
La funzione `biglietto(eta)` deve restituire il prezzo:

- **gratis** (0) sotto i 6 anni
- **5** da 6 a 17 anni
- **10** da 18 a 64 anni
- **6** da 65 anni in su

C'è più di un bug: trovali e correggili tutti.

# Codice
```javascript
function biglietto(eta) {
  if (eta < 6) {
    return 0;
  } else if (eta < 17) {
    return 5;
  } else if (eta > 65) {
    return 6;
  } else {
    return 10;
  }
}

console.log(biglietto(30));
```

# Test
```javascript
eq("3 anni: gratis", biglietto(3), 0);
eq("6 anni: 5", biglietto(6), 5);
eq("17 anni: 5", biglietto(17), 5);
eq("18 anni: 10", biglietto(18), 10);
eq("64 anni: 10", biglietto(64), 10);
eq("65 anni: 6", biglietto(65), 6);
eq("90 anni: 6", biglietto(90), 6);
```

# Suggerimenti
1. Prova a pensare ai casi limite: cosa succede con 17 anni? E con 65?
2. "da 6 a 17" include il 17: quindi la condizione deve essere `eta <= 17` (o `eta < 18`).
3. "da 65 in su" include il 65: serve `>=`.

# Soluzione
```javascript
function biglietto(eta) {
  if (eta < 6) {
    return 0;
  } else if (eta <= 17) {
    return 5;
  } else if (eta >= 65) {
    return 6;
  } else {
    return 10;
  }
}

console.log(biglietto(30));
```
