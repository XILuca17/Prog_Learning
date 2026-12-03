---
title: "Boss: il fabbro delle funzioni"
type: boss
xp: 120
---

# Spiegazione
Il fabbro forgia funzioni a partire da altre funzioni.

# Esempio
```typescript
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```typescript
// scrivi qui
```

# Fase 1
Definisci `type Regola = (n: number) => boolean` e `tutte(regole: Regola[]): Regola`: una regola che è vera solo se lo sono tutte.

# Test 1
```typescript
const pari: Regola = (n) => n % 2 === 0;
const grande: Regola = (n) => n > 10;
eq("pari e grande", tutte([pari, grande])(12), true);
eq("non grande", tutte([pari, grande])(4), false);
eq("nessuna regola", tutte([])(1), true);
```

# Suggerimenti 1
1. Restituisci `(n) => regole.every((r) => r(n))`.
2. Il tipo di ritorno è `Regola`.

# Fase 2
Scrivi `conta(numeri: number[], r: Regola): [number, number]`: quanti numeri rispettano la regola e quanti no.

# Test 2
```typescript
eq("conta", conta([1, 2, 3, 4], (n) => n > 2), [2, 2]);
```

# Suggerimenti 2
1. Due contatori.
2. Restituisci la tupla `[si, no]`.

# Fase 3
Scrivi `componi(...fs: ((n: number) => number)[]): (n: number) => number`: applica le funzioni in ordine.

# Test 3
```typescript
eq("componi", componi((n) => n + 1, (n) => n * 10)(2), 30);
eq("nessuna", componi()(5), 5);
```

# Suggerimenti 3
1. Restituisci `(n) => fs.reduce((acc, f) => f(acc), n)`.
2. Il parametro rest è un array di funzioni.

# Suggerimenti
1. Restituisci `(n) => regole.every((r) => r(n))`.
2. Il tipo di ritorno è `Regola`.

# Soluzione
```typescript
type Regola = (n: number) => boolean;

function tutte(regole: Regola[]): Regola {
  return (n) => regole.every((r) => r(n));
}

function conta(numeri: number[], r: Regola): [number, number] {
  let si = 0;
  let no = 0;
  for (const n of numeri) {
    if (r(n)) si++;
    else no++;
  }
  return [si, no];
}

function componi(...fs: ((n: number) => number)[]): (n: number) => number {
  return (n) => fs.reduce((acc, f) => f(acc), n);
}
```
