---
title: "Readonly"
type: code
xp: 25
---

# Spiegazione
`Readonly<T>` rende tutte le proprietà in sola lettura; `readonly T[]` (o `ReadonlyArray<T>`) è un array che non si può modificare: niente `push`, `sort`, assegnazioni…

```typescript
function somma(numeri: readonly number[]): number {
  numeri.push(1);   // errore!
  return numeri.reduce((s, n) => s + n, 0);
}
```

È un modo per **promettere** che la funzione non tocca i dati ricevuti.

# Esempio
```typescript
const fisso: Readonly<{ x: number }> = { x: 1 };
console.log(fisso.x);
```

# Esercizio
Scrivi `ordinati(numeri: readonly number[]): number[]`: restituisce una **copia** ordinata in modo crescente (su un `readonly` non puoi chiamare `sort` direttamente).

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
const n: readonly number[] = [3, 1, 2];
eq("ordinati", ordinati(n), [1, 2, 3]);
eq("originale", n, [3, 1, 2]);
```

# Suggerimenti
1. Copia con `[...numeri]`.
2. Poi `.sort((a, b) => a - b)`.

# Soluzione
```typescript
function ordinati(numeri: readonly number[]): number[] {
  return [...numeri].sort((a, b) => a - b);
}
```
