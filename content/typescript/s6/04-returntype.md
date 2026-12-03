---
title: "Tipi ricavati: typeof e ReturnType"
type: code
xp: 25
---

# Spiegazione
Puoi ricavare un tipo da un valore già esistente:

- `typeof x` (in posizione di tipo): il tipo della variabile `x`
- `ReturnType<typeof f>`: il tipo restituito dalla funzione `f`

```typescript
const base = { vita: 100, forza: 5 };
type Statistiche = typeof base;   // { vita: number; forza: number }
```

# Esempio
```typescript
function crea() {
  return { nome: "Ada", livello: 1 };
}
type Eroe = ReturnType<typeof crea>;
const e: Eroe = { nome: "Bob", livello: 2 };
console.log(e.nome);
```

# Esercizio
Data la funzione `nuovoNemico` (già scritta), definisci `type Nemico = ReturnType<typeof nuovoNemico>` e `piuForte(a: Nemico, b: Nemico): Nemico` (a parità, `a`).

# Codice
```typescript
function nuovoNemico(nome: string, forza: number) {
  return { nome, forza, vivo: true };
}

// scrivi qui
```

# Test
```typescript
const o = nuovoNemico("orco", 5);
const t = nuovoNemico("troll", 9);
eq("più forte", piuForte(o, t).nome, "troll");
eq("parità", piuForte(o, nuovoNemico("x", 5)).nome, "orco");
// @ts-expect-error: a un Nemico serve anche vivo
const n: Nemico = { nome: "a", forza: 1 };
```

# Suggerimenti
1. `type Nemico = ReturnType<typeof nuovoNemico>;`
2. Confronta le forze.

# Soluzione
```typescript
function nuovoNemico(nome: string, forza: number) {
  return { nome, forza, vivo: true };
}

type Nemico = ReturnType<typeof nuovoNemico>;

function piuForte(a: Nemico, b: Nemico): Nemico {
  return b.forza > a.forza ? b : a;
}
```
