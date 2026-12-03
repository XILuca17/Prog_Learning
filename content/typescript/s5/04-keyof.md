---
title: "Le chiavi di un tipo: keyof"
type: code
xp: 25
---

# Spiegazione
`keyof T` è l'unione dei **nomi delle proprietà** di `T`. Insieme ai generici permette funzioni sicure sulle chiavi:

```typescript
type Eroe = { nome: string; vita: number };
type Chiave = keyof Eroe;   // "nome" | "vita"

function leggi<T, K extends keyof T>(o: T, k: K): T[K] {
  return o[k];
}
```

`T[K]` è il tipo della proprietà `K` di `T`.

# Esempio
```typescript
const eroe = { nome: "Ada", vita: 3 };
function leggi<T, K extends keyof T>(o: T, k: K): T[K] {
  return o[k];
}
console.log(leggi(eroe, "vita") + 1);
```

# Esercizio
Scrivi `estrai<T, K extends keyof T>(lista: T[], k: K): T[K][]`: per ogni oggetto prende il valore della proprietà `k`.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
const eroi = [{ nome: "Ada", vita: 3 }, { nome: "Bob", vita: 5 }];
eq("nomi", estrai(eroi, "nome"), ["Ada", "Bob"]);
const vite: number[] = estrai(eroi, "vita");
eq("vite", vite, [3, 5]);
// @ts-expect-error: forza non è una chiave
estrai(eroi, "forza");
```

# Suggerimenti
1. `K extends keyof T` limita le chiavi ammesse.
2. `lista.map((o) => o[k])`

# Soluzione
```typescript
function estrai<T, K extends keyof T>(lista: T[], k: K): T[K][] {
  return lista.map((o) => o[k]);
}
```
