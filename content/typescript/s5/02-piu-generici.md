---
title: "Più parametri di tipo"
type: code
xp: 25
---

# Spiegazione
Si possono usare più generici insieme:

```typescript
function coppia<A, B>(a: A, b: B): [A, B] {
  return [a, b];
}
coppia("Ada", 9);   // [string, number]
```

# Esempio
```typescript
function scambia<A, B>(c: [A, B]): [B, A] {
  return [c[1], c[0]];
}
console.log(scambia(["x", 1])[0]);
```

# Esercizio
Scrivi `mappa<T, U>(lista: T[], f: (x: T) => U): U[]` con un ciclo (senza usare `map`).

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("lunghezze", mappa(["re", "drago"], (s) => s.length), [2, 5]);
const n: number[] = mappa(["a"], (s) => s.length);
// @ts-expect-error: qui escono stringhe, non numeri
const m: number[] = mappa([1], (x) => String(x));
```

# Suggerimenti
1. Due generici: `<T, U>`.
2. Il risultato è `U[]`.

# Soluzione
```typescript
function mappa<T, U>(lista: T[], f: (x: T) => U): U[] {
  const r: U[] = [];
  for (const x of lista) r.push(f(x));
  return r;
}
```
