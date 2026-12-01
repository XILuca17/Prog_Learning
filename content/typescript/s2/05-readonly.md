---
title: readonly e as const
type: order
xp: 30
---

# Spiegazione
TypeScript può impedire le modifiche:

- `readonly` su una proprietà: si può leggere ma non assegnare
- `ReadonlyArray<T>` o `readonly T[]`: niente `push`, `pop`, `sort` sul posto
- `as const` rende tutto immutabile **e** trasforma i valori in tipi letterali

```typescript
const COLORI = ["rosso", "verde"] as const;
type Colore = (typeof COLORI)[number];   // "rosso" | "verde"
```

È un modo potentissimo per avere **una sola fonte di verità**: la lista dei valori e il tipo derivano dalla stessa riga.

# Esempio
```typescript
const config = { versione: 2, nome: "pixel" } as const;
// config.versione = 3;   // errore: proprietà di sola lettura
```

# Esercizio
Riordina le righe: crea la lista immutabile `LIVELLI`, il tipo `Livello` derivato da essa e la funzione `prossimo` che restituisce il livello successivo (o `null` dopo l'ultimo).

# Codice
```typescript
const LIVELLI = ["facile", "medio", "difficile"] as const;
type Livello = (typeof LIVELLI)[number];
function prossimo(l: Livello): Livello | null {
  const i = LIVELLI.indexOf(l);
  return i < LIVELLI.length - 1 ? LIVELLI[i + 1] : null;
}
```

# Test
```typescript
eq("dopo facile", prossimo("facile"), "medio");
eq("dopo difficile", prossimo("difficile"), null);
const tutti: readonly Livello[] = LIVELLI;
eq("lista", tutti.length, 3);
```

# Suggerimenti
1. La lista va dichiarata per prima: il tipo `Livello` dipende da lei.
2. Poi viene la funzione, con il corpo tra graffe.
3. Nel corpo, prima si trova la posizione con `indexOf`, poi si restituisce il risultato.

# Soluzione
```typescript
const LIVELLI = ["facile", "medio", "difficile"] as const;
type Livello = (typeof LIVELLI)[number];
function prossimo(l: Livello): Livello | null {
  const i = LIVELLI.indexOf(l);
  return i < LIVELLI.length - 1 ? LIVELLI[i + 1] : null;
}
```
