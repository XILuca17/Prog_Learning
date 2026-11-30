---
title: Annotazioni di tipo
type: bug
xp: 20
---

# Spiegazione
In TypeScript puoi dire che **tipo** ha una variabile scrivendolo dopo i due punti:

```typescript
let nome: string = "Ada";
let eta: number = 36;
let attivo: boolean = true;
```

Se provi a mettere un valore del tipo sbagliato, il **compilatore** ti blocca prima di eseguire il programma. È come un correttore automatico per il codice!

Spesso il tipo si può omettere: TypeScript lo **deduce** da solo (`let x = 5` è un `number`).

# Esempio
```typescript
let punti: number = 10;
punti = punti + 5;      // ok
// punti = "tanti";     // errore: string non è number
console.log(punti);
```

# Esercizio
Questo programma non compila: ci sono errori di tipo. Correggili **senza cambiare i tipi dichiarati**, in modo che stampi:

```output
Livello 3 di Ada
```

# Codice
```typescript
const giocatore: string = "Ada";
let livello: number = "2";
livello = livello + 1;
const completo: boolean = "no";
console.log(`Livello ${livello} di ${giocatore}`);
```

# Output atteso
```
Livello 3 di Ada
```

# Suggerimenti
1. Leggi i messaggi di errore: dicono quale valore non è del tipo giusto.
2. `"2"` (tra virgolette) è una stringa; un numero si scrive senza virgolette.
3. Un `boolean` può valere solo `true` o `false`.

# Soluzione
```typescript
const giocatore: string = "Ada";
let livello: number = 2;
livello = livello + 1;
const completo: boolean = false;
console.log(`Livello ${livello} di ${giocatore}`);
```
