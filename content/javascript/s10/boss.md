---
title: "Boss: il Re Spettro dei callback"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss di JavaScript usa ogni strumento.

# Esempio
```javascript
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```javascript
// scrivi qui
```

# Fase 1
Scrivi `creaCache(f)`: restituisce una funzione che chiama `f(x)` solo la prima volta per ogni `x` e poi riusa il risultato (usa una `Map` in una closure).

# Test 1
```javascript
let chiamate = 0;
const lento = (x) => { chiamate++; return x * x; };
const veloce = creaCache(lento);
eq("risultato", veloce(4), 16);
veloce(4);
eq("una sola chiamata", chiamate, 1);
```

# Suggerimenti 1
1. Una `const memo = new Map();` dentro `creaCache`.
2. Se `memo.has(x)` restituisci `memo.get(x)`.

# Fase 2
Scrivi `unici(liste)`: riceve un array di array e restituisce tutti i valori distinti, ordinati come stringhe.

# Test 2
```javascript
eq("unici", unici([["b", "a"], ["a", "c"]]), ["a", "b", "c"]);
```

# Suggerimenti 2
1. `new Set(liste.flat())`
2. Poi `[...set].sort()`.

# Fase 3
Scrivi `async function soloRiuscite(lavori)`: riceve un array di funzioni che restituiscono Promise, le avvia tutte e restituisce l'array dei risultati (in ordine) **solo di quelle riuscite**. Usa `Promise.allSettled`, che dà oggetti `{ status, value }`.

# Test 3
```javascript
const ok = (v) => () => Promise.resolve(v);
const ko = () => () => Promise.reject(new Error("x"));
eq("riuscite", await soloRiuscite([ok(1), ko(), ok(3)]), [1, 3]);
```

# Suggerimenti 3
1. `await Promise.allSettled(lavori.map((f) => f()))`
2. Filtra `status === "fulfilled"` e prendi `value`.

# Suggerimenti
1. Una `const memo = new Map();` dentro `creaCache`.
2. Se `memo.has(x)` restituisci `memo.get(x)`.

# Soluzione
```javascript
function creaCache(f) {
  const memo = new Map();
  return (x) => {
    if (!memo.has(x)) memo.set(x, f(x));
    return memo.get(x);
  };
}

function unici(liste) {
  return [...new Set(liste.flat())].sort();
}

async function soloRiuscite(lavori) {
  const esiti = await Promise.allSettled(lavori.map((f) => f()));
  return esiti.filter((e) => e.status === "fulfilled").map((e) => e.value);
}
```
