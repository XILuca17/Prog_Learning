---
title: "Tutto insieme: Promise.all"
type: code
xp: 25
---

# Spiegazione
`Promise.all([p1, p2, ...])` aspetta **tutte** le Promise in parallelo e restituisce l'array dei risultati, nello stesso ordine:

```javascript
const [a, b] = await Promise.all([scarica(1), scarica(2)]);
```

È molto più veloce che aspettarle una dopo l'altra.

# Esempio
```javascript
const dopo = (v, ms) => new Promise((r) => setTimeout(() => r(v), ms));
Promise.all([dopo("a", 20), dopo("b", 5)]).then((r) => console.log(r.join("")));
```

# Esercizio
Data `prezzo(nome)` (già scritta, asincrona), definisci `async function totale(nomi)` che chiede tutti i prezzi **in parallelo** con `Promise.all` e restituisce la somma.

# Codice
```javascript
const prezzo = (nome) => new Promise((r) => setTimeout(() => r(nome.length * 10), 5));

// scrivi qui totale
```

# Test
```javascript
eq("totale", await totale(["re", "spada"]), 70);
eq("vuoto", await totale([]), 0);
```

# Suggerimenti
1. `nomi.map(prezzo)` crea un array di Promise.
2. `await Promise.all(...)` e poi `reduce`.

# Soluzione
```javascript
const prezzo = (nome) => new Promise((r) => setTimeout(() => r(nome.length * 10), 5));

async function totale(nomi) {
  const prezzi = await Promise.all(nomi.map(prezzo));
  return prezzi.reduce((s, p) => s + p, 0);
}
```
