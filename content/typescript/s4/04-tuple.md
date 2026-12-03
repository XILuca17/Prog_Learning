---
title: "Tuple"
type: code
xp: 25
---

# Spiegazione
Una **tupla** è un array con un numero fisso di elementi, ognuno con il suo tipo:

```typescript
const punto: [number, number] = [3, 4];
const voce: [string, number] = ["Ada", 9];
const [nome, voto] = voce;
```

Utile per restituire più valori da una funzione.

# Esempio
```typescript
function divisione(a: number, b: number): [number, number] {
  return [Math.floor(a / b), a % b];
}
const [q, r] = divisione(17, 5);
console.log(q, r);
```

# Esercizio
Scrivi `minMax(numeri: number[]): [number, number]` che restituisce la tupla `[minimo, massimo]`.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("estremi", minMax([4, 9, 1]), [1, 9]);
const [a, b]: [number, number] = minMax([2]);
eq("uno solo", a + b, 4);
```

# Suggerimenti
1. Il tipo di ritorno è `[number, number]`.
2. `Math.min(...numeri)` e `Math.max(...numeri)`.

# Soluzione
```typescript
function minMax(numeri: number[]): [number, number] {
  return [Math.min(...numeri), Math.max(...numeri)];
}
```
