---
title: Destrutturazione e spread
type: predict
xp: 25
---

# Spiegazione
La **destrutturazione** estrae valori da array e oggetti in variabili:

```javascript
const [primo, secondo] = [10, 20];
const { nome, eta = 18 } = { nome: "Ada" };   // valore predefinito
const { nome: chiamato } = { nome: "Bob" };   // rinomina
```

Lo **spread** `...` "apre" array e oggetti:

```javascript
const tutti = [...[1, 2], ...[3]];          // [1, 2, 3]
const copia = { ...utente, eta: 30 };       // copia con una proprietà cambiata
const [testa, ...coda] = [1, 2, 3];         // rest: coda = [2, 3]
```

# Esempio
```javascript
const punto = { x: 3, y: 4 };
const { x, ...altro } = punto;
console.log(x, altro);   // 3 { y: 4 }
```

# Esercizio
Prevedi esattamente cosa stampa il programma (con `console.log` gli array si stampano come `[ 1, 2 ]` e gli oggetti come `{ a: 1 }`).

# Codice
```javascript
const eroe = { nome: "Ada", livello: 3, arma: "spada" };
const { nome, livello: lv, scudo = "nessuno" } = eroe;
console.log(nome, lv, scudo);
const [a, , c = 9, ...resto] = [1, 2, undefined, 4, 5];
console.log(a, c, resto);
const potenziato = { ...eroe, livello: lv + 1 };
console.log(potenziato.livello, eroe.livello);
console.log([..."ciao"].length, Math.max(...[4, 8, 2]));
```

# Suggerimenti
1. `livello: lv` rinomina la variabile; `scudo` non esiste nell'oggetto, quindi prende il valore predefinito.
2. La virgola vuota salta un elemento; un valore `undefined` usa il predefinito (9).
3. Lo spread crea una **copia**: l'oggetto originale non cambia.

# Soluzione
```
Ada 3 nessuno
1 9 [ 4, 5 ]
4 3
4 8
```
