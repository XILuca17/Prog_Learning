---
title: let, const e tipi
type: predict
xp: 20
---

# Spiegazione
Le variabili si dichiarano con:

- `let` per valori che possono cambiare
- `const` per valori che non cambiano (costanti)

JavaScript ha pochi tipi di base: numeri, stringhe, booleani (`true`/`false`), `null` e `undefined`.

Attenzione all'operatore `+`: con due numeri **somma**, ma se uno dei due è una stringa **unisce** il testo!

```javascript
console.log(1 + 2);     // 3
console.log("1" + 2);   // "12"
```

# Esempio
```javascript
let vite = 3;
vite = vite - 1;
const nome = "Pixel";
console.log(nome, vite);   // Pixel 2
console.log(typeof vite);  // number
```

# Esercizio
Leggi il programma e scrivi esattamente cosa stampa. Poi premi **Verifica**.

# Codice
```javascript
let a = 5;
let b = "5";
console.log(a + 1);
console.log(b + 1);
a += 10;
console.log(a, typeof b);
```

# Suggerimenti
1. `a` è un numero, `b` è una stringa.
2. Numero + numero = somma; stringa + numero = testo attaccato.
3. `a += 10` significa `a = a + 10`. `console.log` con due valori li separa con uno spazio.

# Soluzione
```
6
51
15 string
```
