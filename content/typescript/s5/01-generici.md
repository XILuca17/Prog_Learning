---
title: "Funzioni generiche"
type: code
xp: 25
---

# Spiegazione
Un **generico** è un tipo "segnaposto", scritto tra `< >`, che viene deciso a ogni uso. Così una funzione funziona con qualsiasi tipo **senza perdere** l'informazione:

```typescript
function primo<T>(lista: T[]): T | undefined {
  return lista[0];
}
const n = primo([1, 2]);      // number | undefined
const s = primo(["a", "b"]);  // string | undefined
```

# Esempio
```typescript
function identita<T>(x: T): T {
  return x;
}
console.log(identita("ciao").length);
```

# Esercizio
Scrivi la funzione generica `ultimo<T>(lista: T[]): T | undefined` che restituisce l'ultimo elemento.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("numeri", ultimo([1, 2, 3]), 3);
eq("vuota", ultimo([]), undefined);
const s: string | undefined = ultimo(["a", "b"]);
eq("stringhe", s, "b");
// @ts-expect-error: da una lista di numeri esce un number, non una string
const x: string | undefined = ultimo([1]);
```

# Suggerimenti
1. `function ultimo<T>(lista: T[]): T | undefined`
2. L'ultimo è `lista[lista.length - 1]`.

# Soluzione
```typescript
function ultimo<T>(lista: T[]): T | undefined {
  return lista[lista.length - 1];
}
```
