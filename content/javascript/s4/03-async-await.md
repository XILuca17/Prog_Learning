---
title: async e await
type: fill
xp: 30
---

# Spiegazione
`async`/`await` permette di scrivere codice asincrono che sembra sincrono:

```javascript
async function caricaProfilo(id) {
  const utente = await trovaUtente(id);      // aspetta senza bloccare tutto
  const amici = await trovaAmici(utente);
  return { utente, amici };                  // una funzione async restituisce sempre una Promise
}
```

- `await` si può usare solo dentro funzioni `async` (o al livello più alto dei moduli)
- `await` "spacchetta" la Promise: restituisce il valore o lancia l'errore
- due `await` uno dopo l'altro vengono eseguiti **in sequenza**

# Esempio
```javascript
const attendi = (ms) => new Promise((r) => setTimeout(r, ms));
async function conto() {
  for (const n of [3, 2, 1]) {
    console.log(n);
    await attendi(5);
  }
  return "via!";
}
```

# Esercizio
Completa `sommaLenta(numeri)`: per ogni numero chiama `lento(n)` (che restituisce una Promise con il doppio del numero) e somma i risultati, **in sequenza**.

# Codice
```javascript
const lento = (n) => new Promise((r) => setTimeout(() => r(n * 2), 2));

___ function sommaLenta(numeri) {
  let totale = 0;
  for (const n of numeri) {
    totale += ___ lento(n);
  }
  ___ totale;
}
```

# Test
```javascript
eq("somma", await sommaLenta([1, 2, 3]), 12);
eq("vuota", await sommaLenta([]), 0);
check("restituisce una Promise", sommaLenta([1]) instanceof Promise);
```

# Suggerimenti
1. Una funzione che usa `await` deve essere dichiarata `async`.
2. Per aspettare il risultato di una Promise si usa `await`.
3. Alla fine si restituisce il totale con `return`.

# Soluzione
```javascript
const lento = (n) => new Promise((r) => setTimeout(() => r(n * 2), 2));

async function sommaLenta(numeri) {
  let totale = 0;
  for (const n of numeri) {
    totale += await lento(n);
  }
  return totale;
}
```
