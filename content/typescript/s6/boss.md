---
title: "Boss: l'officina dei tipi"
type: boss
xp: 120
---

# Spiegazione
Il boss costruisce tipi a partire da altri tipi.

# Esempio
```typescript
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```typescript
type Prodotto = { id: number; nome: string; prezzo: number; scorte: number };

// scrivi qui
```

# Fase 1
Dato `type Prodotto = { id: number; nome: string; prezzo: number; scorte: number }` (già scritto), definisci `type Anteprima = Pick<Prodotto, "nome" | "prezzo">` e `anteprima(p: Prodotto): Anteprima`.

# Test 1
```typescript
eq("anteprima", anteprima({ id: 1, nome: "mela", prezzo: 2, scorte: 9 }), { nome: "mela", prezzo: 2 });
const a: Anteprima = { nome: "x", prezzo: 1 };
// @ts-expect-error
a.scorte;
```

# Suggerimenti 1
1. `Pick<Prodotto, "nome" | "prezzo">`
2. Costruisci l'oggetto con le due proprietà.

# Fase 2
Scrivi `modifica(p: Readonly<Prodotto>, m: Partial<Omit<Prodotto, "id">>): Prodotto`: nuovo prodotto con le modifiche (l'id non si può cambiare).

# Test 2
```typescript
const p: Prodotto = { id: 1, nome: "mela", prezzo: 2, scorte: 9 };
eq("modificato", modifica(p, { prezzo: 3 }), { id: 1, nome: "mela", prezzo: 3, scorte: 9 });
// @ts-expect-error: l'id non è modificabile
modifica(p, { id: 5 });
```

# Suggerimenti 2
1. `{ ...p, ...m }`
2. Il tipo di `m` esclude già `id`.

# Fase 3
Definisci `type Filtri<T> = { [K in keyof T]?: (v: T[K]) => boolean }` e `filtra(lista: Prodotto[], f: Filtri<Prodotto>): Prodotto[]`: tiene i prodotti che rispettano **tutti** i filtri presenti.

# Test 3
```typescript
const lista: Prodotto[] = [{ id: 1, nome: "mela", prezzo: 2, scorte: 0 }, { id: 2, nome: "pera", prezzo: 3, scorte: 5 }, { id: 3, nome: "kiwi", prezzo: 9, scorte: 5 }];
eq("filtrati", filtra(lista, { prezzo: (p) => p < 5, scorte: (s) => s > 0 }).map((p) => p.nome), ["pera"]);
eq("nessun filtro", filtra(lista, {}).length, 3);
```

# Suggerimenti 3
1. Per ogni prodotto, per ogni chiave di `f`, il filtro deve restituire true.
2. Un modo semplice: `(Object.keys(f) as (keyof Prodotto)[]).every((k) => { const g = f[k] as ((v: unknown) => boolean) | undefined; return !g || g(p[k]); })`.

# Suggerimenti
1. `Pick<Prodotto, "nome" | "prezzo">`
2. Costruisci l'oggetto con le due proprietà.

# Soluzione
```typescript
type Prodotto = { id: number; nome: string; prezzo: number; scorte: number };

type Anteprima = Pick<Prodotto, "nome" | "prezzo">;

function anteprima(p: Prodotto): Anteprima {
  return { nome: p.nome, prezzo: p.prezzo };
}

function modifica(p: Readonly<Prodotto>, m: Partial<Omit<Prodotto, "id">>): Prodotto {
  return { ...p, ...m };
}

type Filtri<T> = { [K in keyof T]?: (v: T[K]) => boolean };

function filtra(lista: Prodotto[], f: Filtri<Prodotto>): Prodotto[] {
  const chiavi = Object.keys(f) as (keyof Prodotto)[];
  return lista.filter((p) =>
    chiavi.every((k) => {
      const g = f[k] as ((v: unknown) => boolean) | undefined;
      return !g || g(p[k]);
    }),
  );
}
```
