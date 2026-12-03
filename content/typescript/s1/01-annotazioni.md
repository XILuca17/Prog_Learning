---
title: "Annotare una variabile"
type: code
xp: 25
---

# Spiegazione
TypeScript è JavaScript con i **tipi**. Dopo il nome di una variabile scrivi `: tipo`:

```typescript
let vite: number = 3;
const nome: string = "Ada";
let vivo: boolean = true;
```

Se poi provi a metterci un valore del tipo sbagliato (`vite = "tre"`), il compilatore ti ferma **prima** di eseguire il programma.

# Esempio
```typescript
let oro: number = 50;
oro = oro + 10;
console.log(oro);
```

# Esercizio
Dichiara `eroe` di tipo `string` con valore `"Ada"`, `livello` di tipo `number` con valore `5` e `attivo` di tipo `boolean` con valore `true`, scrivendo le annotazioni.

# Codice
```typescript
// scrivi qui
```

# Test
```typescript
eq("eroe", eroe, "Ada");
eq("livello", livello, 5);
eq("attivo", attivo, true);
// @ts-expect-error: livello deve essere un number
livello = "cinque";
```

# Suggerimenti
1. `let nome: tipo = valore;`
2. I tipi sono `string`, `number`, `boolean` (in minuscolo).

# Soluzione
```typescript
let eroe: string = "Ada";
let livello: number = 5;
let attivo: boolean = true;
```
