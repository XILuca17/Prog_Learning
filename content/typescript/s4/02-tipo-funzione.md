---
title: "Il tipo di una funzione"
type: code
xp: 25
---

# Spiegazione
Anche le funzioni hanno un tipo: `(parametri) => ritorno`.

```typescript
type Operazione = (a: number, b: number) => number;
const somma: Operazione = (a, b) => a + b;   // a e b sono già number
```

# Esempio
```typescript
type Saluto = (nome: string) => string;
const ciao: Saluto = (n) => `ciao ${n}`;
console.log(ciao("Ada"));
```

# Esercizio
Definisci il tipo `Trasforma = (n: number) => number` e la costante `triplo: Trasforma`.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("triplo", triplo(4), 12);
const f: Trasforma = triplo;
// @ts-expect-error: deve restituire un number
const g: Trasforma = (n) => "x";
```

# Suggerimenti
1. `type Trasforma = (n: number) => number;`
2. `const triplo: Trasforma = (n) => n * 3;`

# Soluzione
```typescript
type Trasforma = (n: number) => number;

const triplo: Trasforma = (n) => n * 3;
```
