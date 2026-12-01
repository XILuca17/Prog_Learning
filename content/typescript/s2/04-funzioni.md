---
title: Tipi delle funzioni e overload
type: predict
xp: 30
---

# Spiegazione
Anche le funzioni hanno un tipo:

```typescript
type Operazione = (a: number, b: number) => number;
const somma: Operazione = (a, b) => a + b;    // i parametri sono già tipizzati
```

Parametri opzionali (`x?: number`), predefiniti (`x = 1`) e rest (`...xs: number[]`) hanno tutti un tipo.

Gli **overload** descrivono più "firme" per la stessa funzione:

```typescript
function doppio(x: number): number;
function doppio(x: string): string;
function doppio(x: number | string) {
  return typeof x === "number" ? x * 2 : x + x;
}
```

`void` indica che una funzione non restituisce nulla di utile.

# Esempio
```typescript
const applica = (f: (n: number) => number, ...xs: number[]): number[] => xs.map(f);
console.log(applica((n) => n * n, 1, 2, 3));   // [ 1, 4, 9 ]
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```typescript
type Op = (a: number, b: number) => number;
const ops: Record<string, Op> = {
  "+": (a, b) => a + b,
  "*": (a, b) => a * b,
  "-": (a, b) => a - b,
};

function calcola(espr: string, base = 10): number {
  const [a, op, b] = espr.split(" ");
  return ops[op](Number(a), Number(b)) + base;
}

function ripeti(x: string, volte?: number): string {
  return x.repeat(volte ?? 2);
}

console.log(calcola("3 * 4"));
console.log(calcola("9 - 2", 0));
console.log(ripeti("ab"), ripeti("z", 3));
console.log([1, 2, 3].map((n) => ops["+"](n, n)).join(","));
```

# Suggerimenti
1. Il secondo parametro `base` vale 10 se non lo passi.
2. `volte ?? 2` usa 2 quando `volte` è `undefined`.
3. `ops["+"](n, n)` raddoppia ogni numero.

# Soluzione
```
22
7
abab zzz
2,4,6
```
