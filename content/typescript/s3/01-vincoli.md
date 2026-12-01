---
title: Generici con vincoli
type: code
xp: 30
---

# Spiegazione
Un generico può essere **vincolato** con `extends`: accetta solo i tipi che hanno certe caratteristiche.

```typescript
function piuLungo<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}
piuLungo("ciao", "hi");        // ok: le stringhe hanno length
piuLungo([1, 2], [3]);         // ok: anche gli array
// piuLungo(10, 20);           // errore: i numeri non hanno length
```

`keyof T` è l'unione dei nomi delle proprietà di `T`. Con `K extends keyof T` puoi accettare solo chiavi esistenti, e `T[K]` è il tipo della proprietà:

```typescript
function leggi<T, K extends keyof T>(obj: T, chiave: K): T[K] {
  return obj[chiave];
}
```

# Esempio
```typescript
const u = { nome: "Ada", eta: 36 };
const n = leggi(u, "eta");    // n è di tipo number
// leggi(u, "email");         // errore: "email" non è una chiave di u
```

# Esercizio
Scrivi:

1. `prendi<T, K extends keyof T>(lista: T[], chiave: K): T[K][]` → i valori di quella proprietà per ogni elemento
2. `ordinaPer<T>(lista: T[], chiave: keyof T): T[]` → una nuova lista ordinata in modo crescente secondo quella proprietà
3. `primo<T>(lista: T[]): T | undefined`

# Codice
```typescript
// scrivi qui le tre funzioni generiche

```

# Test
```typescript
const eroi = [{ nome: "Cid", livello: 2 }, { nome: "Ada", livello: 9 }];
eq("prendi", prendi(eroi, "nome"), ["Cid", "Ada"]);
eq("ordina per nome", ordinaPer(eroi, "nome").map((e) => e.nome), ["Ada", "Cid"]);
eq("ordina per livello", ordinaPer(eroi, "livello").map((e) => e.livello), [2, 9]);
eq("lista originale intatta", eroi[0].nome, "Cid");
eq("primo", primo([7, 8]), 7);
eq("primo di vuota", primo([]), undefined);
```

# Suggerimenti
1. `prendi` è un `map`: `lista.map((x) => x[chiave])`.
2. In `ordinaPer` copia la lista (`[...lista]`) e ordina con `(a, b) => (a[chiave] < b[chiave] ? -1 : a[chiave] > b[chiave] ? 1 : 0)`.
3. `primo` restituisce semplicemente `lista[0]`.

# Soluzione
```typescript
function prendi<T, K extends keyof T>(lista: T[], chiave: K): T[K][] {
  return lista.map((x) => x[chiave]);
}

function ordinaPer<T>(lista: T[], chiave: keyof T): T[] {
  return [...lista].sort((a, b) => (a[chiave] < b[chiave] ? -1 : a[chiave] > b[chiave] ? 1 : 0));
}

function primo<T>(lista: T[]): T | undefined {
  return lista[0];
}
```
