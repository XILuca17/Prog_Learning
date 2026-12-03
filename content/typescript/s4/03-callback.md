---
title: "Callback tipizzate"
type: code
xp: 25
---

# Spiegazione
Quando una funzione riceve un'altra funzione, se ne scrive il tipo nel parametro:

```typescript
function applica(n: number, f: (x: number) => number): number {
  return f(n);
}
```

# Esempio
```typescript
function dueVolte(f: () => void): void {
  f();
  f();
}
dueVolte(() => console.log("eco"));
```

# Esercizio
Scrivi `filtra(numeri: number[], tieni: (n: number) => boolean): number[]` con un ciclo (senza usare `filter`).

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("pari", filtra([1, 2, 3, 4], (n) => n % 2 === 0), [2, 4]);
// @ts-expect-error: la callback deve restituire boolean
filtra([1], (n) => "si");
```

# Suggerimenti
1. Il tipo del parametro è `(n: number) => boolean`.
2. Ricorda di tipizzare l'array risultato: `const r: number[] = [];`.

# Soluzione
```typescript
function filtra(numeri: number[], tieni: (n: number) => boolean): number[] {
  const r: number[] = [];
  for (const n of numeri) if (tieni(n)) r.push(n);
  return r;
}
```
