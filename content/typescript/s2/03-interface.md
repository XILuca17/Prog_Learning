---
title: "interface"
type: code
xp: 25
---

# Spiegazione
`interface` è un altro modo di descrivere la forma di un oggetto, molto usato per oggetti e classi:

```typescript
interface Animale {
  nome: string;
  zampe: number;
}
const gatto: Animale = { nome: "Micio", zampe: 4 };
```

`type` e `interface` per gli oggetti sono quasi equivalenti; `interface` si può estendere (prossimo livello).

# Esempio
```typescript
interface Libro {
  titolo: string;
  pagine: number;
}
const l: Libro = { titolo: "Dune", pagine: 600 };
console.log(l.titolo);
```

# Esercizio
Definisci l'interfaccia `Missione` con `titolo` (string), `ricompensa` (number) e `completata` (boolean), e `totaleRicompense(m: Missione[]): number` che somma le ricompense delle missioni completate.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("totale", totaleRicompense([{ titolo: "a", ricompensa: 10, completata: true }, { titolo: "b", ricompensa: 99, completata: false }, { titolo: "c", ricompensa: 5, completata: true }]), 15);
```

# Suggerimenti
1. `interface Missione { ... }` con tre proprietà.
2. `filter` le completate, poi `reduce` le ricompense.

# Soluzione
```typescript
interface Missione {
  titolo: string;
  ricompensa: number;
  completata: boolean;
}

function totaleRicompense(m: Missione[]): number {
  return m.filter((x) => x.completata).reduce((s, x) => s + x.ricompensa, 0);
}
```
