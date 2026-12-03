---
title: "Boss: il quartiermastro degli array"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro gestisce l'inventario della nave.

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
Scrivi `aggiungiUnico(lista, oggetto)`: aggiunge l'oggetto solo se non c'è già e restituisce la lista.

# Test 1
```javascript
eq("aggiunto", aggiungiUnico(["a"], "b"), ["a", "b"]);
eq("doppione", aggiungiUnico(["a"], "a"), ["a"]);
```

# Suggerimenti 1
1. `if (!lista.includes(oggetto))`
2. Poi `push` e `return lista;`.

# Fase 2
Scrivi `nomiCostosi(oggetti, soglia)`: riceve oggetti `{ nome, prezzo }` e restituisce i **nomi** di quelli con prezzo almeno uguale alla soglia, in ordine alfabetico.

# Test 2
```javascript
eq("costosi", nomiCostosi([{ nome: "spada", prezzo: 50 }, { nome: "arco", prezzo: 70 }, { nome: "mela", prezzo: 1 }], 50), ["arco", "spada"]);
```

# Suggerimenti 2
1. `filter` poi `map((o) => o.nome)`.
2. Infine `sort()` (per le stringhe va bene senza argomenti).

# Fase 3
Scrivi `valoreTotale(oggetti)`: la somma dei prezzi con `reduce`.

# Test 3
```javascript
eq("totale", valoreTotale([{ nome: "a", prezzo: 5 }, { nome: "b", prezzo: 7 }]), 12);
eq("vuoto", valoreTotale([]), 0);
```

# Suggerimenti 3
1. `oggetti.reduce((s, o) => s + o.prezzo, 0)`
2. Non dimenticare il valore iniziale 0.

# Suggerimenti
1. `if (!lista.includes(oggetto))`
2. Poi `push` e `return lista;`.

# Soluzione
```javascript
function aggiungiUnico(lista, oggetto) {
  if (!lista.includes(oggetto)) lista.push(oggetto);
  return lista;
}

function nomiCostosi(oggetti, soglia) {
  return oggetti.filter((o) => o.prezzo >= soglia).map((o) => o.nome).sort();
}

function valoreTotale(oggetti) {
  return oggetti.reduce((s, o) => s + o.prezzo, 0);
}
```
