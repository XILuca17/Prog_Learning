---
title: "Boss: il carrello dell'alchimista"
type: boss
xp: 120
---

# Spiegazione
L'Alchimista Distratto ha perso il conto delle sue pozioni. Aiutalo con un carrello scritto in JavaScript moderno: **arrow function, destrutturazione, spread, metodi degli array, reduce e closure**.

# Esempio
```javascript
const prezzi = [{ p: 3, q: 2 }, { p: 1, q: 5 }];
console.log(prezzi.reduce((s, { p, q }) => s + p * q, 0));   // 11
```

# Esercizio
Un articolo è un oggetto `{ nome, prezzo, quantita }`. Le funzioni non devono **mai** modificare l'array ricevuto: restituiscono sempre nuovi array.

# Codice
```javascript
const aggiungi = (carrello, articolo) => {};

const totale = (carrello) => {};

const creaSconto = (percentuale) => {};
```

# Fase 1
Scrivi `aggiungi(carrello, articolo)`: restituisce un **nuovo** carrello; se un articolo con lo stesso nome c'è già, ne somma la quantità invece di duplicarlo.

# Test 1
```javascript
const c0 = [];
const c1 = aggiungi(c0, { nome: "pozione", prezzo: 5, quantita: 1 });
const c2 = aggiungi(c1, { nome: "pozione", prezzo: 5, quantita: 2 });
eq("nuovo articolo", c1, [{ nome: "pozione", prezzo: 5, quantita: 1 }]);
eq("quantità sommata", c2, [{ nome: "pozione", prezzo: 5, quantita: 3 }]);
eq("originale intatto", c0.length, 0);
eq("c1 intatto", c1[0].quantita, 1);
```

# Fase 2
Scrivi `totale(carrello)`: la somma di prezzo × quantità, arrotondata a 2 decimali (come numero).

# Test 2
```javascript
eq("totale vuoto", totale([]), 0);
eq("totale", totale([{ nome: "a", prezzo: 1.1, quantita: 3 }, { nome: "b", prezzo: 2, quantita: 1 }]), 5.3);
```

# Fase 3
Scrivi `creaSconto(percentuale)`: restituisce una funzione che, dato un carrello, restituisce un nuovo carrello con tutti i prezzi scontati (arrotondati a 2 decimali).

# Test 3
```javascript
const meta = creaSconto(50);
const carrello = [{ nome: "elmo", prezzo: 9, quantita: 1 }];
eq("scontato", meta(carrello), [{ nome: "elmo", prezzo: 4.5, quantita: 1 }]);
eq("originale intatto", carrello[0].prezzo, 9);
eq("sconto del 10%", totale(creaSconto(10)([{ nome: "x", prezzo: 3.33, quantita: 3 }])), 9);
```

# Suggerimenti
1. In `aggiungi` usa `findIndex`; se esiste, crea l'array con `map` restituendo `{ ...a, quantita: a.quantita + articolo.quantita }` per quello giusto; altrimenti `[...carrello, { ...articolo }]`.
2. Per arrotondare a 2 decimali: `Math.round(x * 100) / 100`.
3. `creaSconto` restituisce `(carrello) => carrello.map((a) => ({ ...a, prezzo: ... }))`.

# Soluzione
```javascript
const arrotonda = (x) => Math.round(x * 100) / 100;

const aggiungi = (carrello, articolo) => {
  const i = carrello.findIndex((a) => a.nome === articolo.nome);
  if (i === -1) return [...carrello, { ...articolo }];
  return carrello.map((a, j) => (j === i ? { ...a, quantita: a.quantita + articolo.quantita } : a));
};

const totale = (carrello) => arrotonda(carrello.reduce((s, { prezzo, quantita }) => s + prezzo * quantita, 0));

const creaSconto = (percentuale) => (carrello) =>
  carrello.map((a) => ({ ...a, prezzo: arrotonda(a.prezzo * (1 - percentuale / 100)) }));
```
