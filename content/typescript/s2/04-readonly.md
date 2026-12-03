---
title: "Proprietà in sola lettura: readonly"
type: code
xp: 25
---

# Spiegazione
`readonly` impedisce di modificare una proprietà dopo la creazione:

```typescript
interface Carta {
  readonly id: number;
  nome: string;
}
const c: Carta = { id: 1, nome: "Drago" };
c.nome = "Fenice";   // ok
c.id = 2;            // errore!
```

# Esempio
```typescript
type Coord = { readonly x: number; readonly y: number };
const origine: Coord = { x: 0, y: 0 };
console.log(origine.x);
```

# Esercizio
Definisci l'interfaccia `Giocatore` con `id` **readonly** (number) e `punti` (number), e `premia(g: Giocatore, p: number): void` che aggiunge punti al giocatore.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
const g: Giocatore = { id: 7, punti: 10 };
premia(g, 5);
eq("punti", g.punti, 15);
// @ts-expect-error: id è readonly
g.id = 8;
```

# Suggerimenti
1. `readonly id: number;`
2. In `premia`: `g.punti += p;`.

# Soluzione
```typescript
interface Giocatore {
  readonly id: number;
  punti: number;
}

function premia(g: Giocatore, p: number): void {
  g.punti += p;
}
```
