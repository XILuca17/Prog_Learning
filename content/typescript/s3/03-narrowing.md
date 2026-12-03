---
title: "Restringere il tipo: typeof"
type: code
xp: 25
---

# Spiegazione
Con un'unione puoi usare solo ciò che vale per **tutti** i tipi. Un controllo con `typeof` **restringe** il tipo dentro il blocco (*narrowing*):

```typescript
function lung(x: string | number): number {
  if (typeof x === "string") {
    return x.length;          // qui x è string
  }
  return x.toString().length; // qui x è number
}
```

# Esempio
```typescript
function doppio(x: number | string): number | string {
  return typeof x === "number" ? x * 2 : x + x;
}
console.log(doppio(4), doppio("ab"));
```

# Esercizio
Scrivi `normalizza(x: number | string | string[]): string[]`: un numero diventa `[String(x)]`, una stringa `[x]`, un array resta com'è.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("numero", normalizza(3), ["3"]);
eq("stringa", normalizza("a"), ["a"]);
eq("array", normalizza(["a", "b"]), ["a", "b"]);
```

# Suggerimenti
1. Due controlli con `typeof`.
2. Per l'array non serve controllo: è l'unico caso rimasto.

# Soluzione
```typescript
function normalizza(x: number | string | string[]): string[] {
  if (typeof x === "number") return [String(x)];
  if (typeof x === "string") return [x];
  return x;
}
```
