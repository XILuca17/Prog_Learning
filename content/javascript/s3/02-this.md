---
title: Il mistero di this
type: predict
xp: 30
---

# Spiegazione
In JavaScript `this` dipende da **come** viene chiamata una funzione:

- `obj.metodo()` → `this` è `obj`
- una funzione "staccata" dal suo oggetto perde `this` (diventa `undefined` in modalità strict)
- le **arrow function** non hanno un loro `this`: usano quello del contesto in cui sono state scritte
- `f.bind(obj)` crea una funzione con `this` fissato per sempre; `f.call(obj, ...)` la chiama subito con quel `this`

# Esempio
```javascript
const contatore = {
  n: 0,
  piu() { this.n++; return this.n; },
};
const f = contatore.piu.bind(contatore);
f(); f();
console.log(contatore.n);   // 2
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```javascript
const gatto = {
  nome: "Pixel",
  verso() {
    return `${this.nome}: miao`;
  },
  dopo() {
    return [1, 2].map(() => this.nome).join("+");
  },
};
console.log(gatto.verso());
console.log(gatto.dopo());
const cane = { nome: "Fido" };
console.log(gatto.verso.call(cane));
const legato = gatto.verso.bind({ nome: "Bit" });
console.log(legato());
console.log(typeof legato, legato.call(cane));
```

# Suggerimenti
1. Dentro `dopo`, l'arrow function usa il `this` di `dopo`, cioè `gatto`.
2. `call(cane)` chiama `verso` con `this = cane`.
3. Una funzione creata con `bind` mantiene il suo `this` anche se poi usi `call`.

# Soluzione
```
Pixel: miao
Pixel+Pixel
Fido: miao
Bit: miao
function Bit: miao
```
