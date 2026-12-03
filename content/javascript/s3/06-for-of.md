---
title: "Scorrere un array: for...of"
type: code
xp: 25
---

# Spiegazione
`for (const x of array)` passa per **ogni elemento**, senza bisogno di indici:

```javascript
const zaino = ["spada", "mappa"];
for (const oggetto of zaino) {
  console.log(oggetto);
}
```

Funziona anche sulle stringhe, carattere per carattere.

# Esempio
```javascript
let lettere = 0;
for (const c of "pixel") {
  lettere++;
}
console.log(lettere);
```

# Esercizio
Completa `contaVocali(testo)` con un `for...of`: quante vocali minuscole (a, e, i, o, u) contiene il testo.

# Codice
```javascript
function contaVocali(testo) {
  // scrivi qui
}
```

# Test
```javascript
eq("pixel", contaVocali("pixel"), 2);
eq("nessuna", contaVocali("brr"), 0);
```

# Suggerimenti
1. `for (const c of testo)` scorre i caratteri.
2. `"aeiou".includes(c)` dice se `c` è una vocale.

# Soluzione
```javascript
function contaVocali(testo) {
  let n = 0;
  for (const c of testo) {
    if ("aeiou".includes(c)) n++;
  }
  return n;
}
```
