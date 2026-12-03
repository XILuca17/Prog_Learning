---
title: "Boss: il bibliotecario oscuro"
type: boss
xp: 120
---

# Spiegazione
Il bibliotecario archivia tutto in oggetti.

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
Scrivi `inventario(oggetti)`: da un array di nomi a un oggetto nome → quantità.

# Test 1
```javascript
eq("inventario", inventario(["spada", "pozione", "pozione"]), { spada: 1, pozione: 2 });
```

# Suggerimenti 1
1. Conta con `(inv[o] ?? 0) + 1`.
2. Parti da `{}`.

# Fase 2
Scrivi `piuFrequente(oggetti)`: l'oggetto più presente (a parità, il primo in ordine alfabetico).

# Test 2
```javascript
eq("frequente", piuFrequente(["b", "a", "b", "a", "c"]), "a");
```

# Suggerimenti 2
1. Usa `inventario` e scorri `Object.keys(...).sort()`.
2. Aggiorna la migliore solo se la quantità è strettamente maggiore.

# Fase 3
Scrivi `aggiorna(scheda, modifiche)`: un **nuovo** oggetto con la scheda e le modifiche applicate sopra, senza toccare l'originale.

# Test 3
```javascript
const s = { nome: "Ada", vita: 10 };
eq("aggiornata", aggiorna(s, { vita: 5, oro: 1 }), { nome: "Ada", vita: 5, oro: 1 });
eq("originale", s.vita, 10);
```

# Suggerimenti 3
1. Spread di entrambi.
2. `{ ...scheda, ...modifiche }`

# Suggerimenti
1. Conta con `(inv[o] ?? 0) + 1`.
2. Parti da `{}`.

# Soluzione
```javascript
function inventario(oggetti) {
  const inv = {};
  for (const o of oggetti) inv[o] = (inv[o] ?? 0) + 1;
  return inv;
}

function piuFrequente(oggetti) {
  const inv = inventario(oggetti);
  let migliore = null;
  for (const o of Object.keys(inv).sort()) {
    if (migliore === null || inv[o] > inv[migliore]) migliore = o;
  }
  return migliore;
}

function aggiorna(scheda, modifiche) {
  return { ...scheda, ...modifiche };
}
```
