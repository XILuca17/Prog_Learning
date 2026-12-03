---
title: "any e unknown"
type: code
xp: 25
---

# Spiegazione
- `any` **spegne** i controlli: tutto è permesso (da evitare!)
- `unknown` vuol dire "non so cos'è": **prima** di usarlo devi controllarne il tipo

```typescript
function lunghezza(x: unknown): number {
  if (typeof x === "string") return x.length;   // qui x è string
  return 0;
}
```

# Esempio
```typescript
const dato: unknown = "ciao";
if (typeof dato === "string") console.log(dato.toUpperCase());
```

# Esercizio
Scrivi `comeNumero(x: unknown): number`: se `x` è un number lo restituisce, se è una string restituisce la sua lunghezza, altrimenti 0.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("numero", comeNumero(7), 7);
eq("stringa", comeNumero("ciao"), 4);
eq("altro", comeNumero(true), 0);
```

# Suggerimenti
1. Usa `typeof x === "number"` e `typeof x === "string"`.
2. Dopo il controllo, TypeScript sa che tipo ha `x`.

# Soluzione
```typescript
function comeNumero(x: unknown): number {
  if (typeof x === "number") return x;
  if (typeof x === "string") return x.length;
  return 0;
}
```
