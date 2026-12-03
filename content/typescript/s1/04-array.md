---
title: "Array tipizzati"
type: code
xp: 25
---

# Spiegazione
Un array di numeri si scrive `number[]` (oppure `Array<number>`):

```typescript
const voti: number[] = [7, 9, 6];
const nomi: string[] = ["Ada", "Bob"];
voti.push("dieci");   // errore!
```

# Esempio
```typescript
const zaino: string[] = ["spada"];
zaino.push("mappa");
console.log(zaino.length);
```

# Esercizio
Scrivi `somma(numeri: number[]): number` che restituisce la somma degli elementi.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("somma", somma([1, 2, 3]), 6);
eq("vuoto", somma([]), 0);
// @ts-expect-error: solo numeri
somma(["1"]);
```

# Suggerimenti
1. Il parametro è `numeri: number[]`.
2. Un ciclo `for...of` con un accumulatore.

# Soluzione
```typescript
function somma(numeri: number[]): number {
  let s = 0;
  for (const n of numeri) s += n;
  return s;
}
```
