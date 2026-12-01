---
title: Iteratori e generatori
type: code
xp: 30
---

# Spiegazione
Una funzione **generatore** si dichiara con `function*` e produce valori uno alla volta con `yield`:

```javascript
function* contaFino(n) {
  for (let i = 1; i <= n; i++) yield i;
}
[...contaFino(3)];          // [1, 2, 3]
const g = contaFino(2);
g.next();                   // { value: 1, done: false }
```

Un oggetto diventa **iterabile** (usabile con `for...of` e spread) se ha un metodo `[Symbol.iterator]` che restituisce un iteratore: il modo più facile è scriverlo come generatore.

```javascript
class Squadra {
  constructor(...membri) { this.membri = membri; }
  *[Symbol.iterator]() { yield* this.membri; }
}
```

# Esempio
```javascript
function* infiniti() {
  let n = 0;
  while (true) yield n++;
}
const it = infiniti();
console.log(it.next().value, it.next().value);   // 0 1
```

# Esercizio
Scrivi:

1. il generatore `range(inizio, fine, passo = 1)` (fine esclusa)
2. `prendi(iterabile, n)` → un array con i primi `n` elementi di un iterabile anche infinito
3. la classe `Mazzo` (costruita con un array di carte) che sia iterabile e restituisca le carte **dall'ultima alla prima**

# Codice
```javascript
// scrivi qui

```

# Test
```javascript
eq("range", [...range(0, 10, 3)], [0, 3, 6, 9]);
eq("range vuoto", [...range(5, 5)], []);
function* naturali() { let i = 0; while (true) yield i++; }
eq("prendi da infinito", prendi(naturali(), 4), [0, 1, 2, 3]);
eq("prendi più del disponibile", prendi([1, 2], 5), [1, 2]);
const m = new Mazzo(["A", "B", "C"]);
eq("mazzo iterabile", [...m], ["C", "B", "A"]);
eq("mazzo riusabile", [...m].length, 3);
```

# Suggerimenti
1. `function* range(inizio, fine, passo = 1) { for (let i = inizio; i < fine; i += passo) yield i; }`
2. In `prendi` usa un ciclo `for...of` sull'iterabile e fermati con `break` quando hai `n` elementi.
3. In `Mazzo` scrivi `*[Symbol.iterator]() { ... }` che scorre l'array al contrario.

# Soluzione
```javascript
function* range(inizio, fine, passo = 1) {
  for (let i = inizio; i < fine; i += passo) yield i;
}

function prendi(iterabile, n) {
  const risultato = [];
  if (n <= 0) return risultato;
  for (const x of iterabile) {
    risultato.push(x);
    if (risultato.length >= n) break;
  }
  return risultato;
}

class Mazzo {
  constructor(carte) {
    this.carte = carte;
  }
  *[Symbol.iterator]() {
    for (let i = this.carte.length - 1; i >= 0; i--) yield this.carte[i];
  }
}
```
