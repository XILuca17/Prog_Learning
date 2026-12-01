---
title: Map e Set
type: bug
xp: 30
---

# Spiegazione
Oltre agli oggetti, JavaScript ha due collezioni dedicate:

**Map**: coppie chiave-valore dove la chiave può essere **qualsiasi** valore (anche un oggetto) e l'ordine di inserimento è garantito.

```javascript
const m = new Map();
m.set("Ada", 3).set("Bob", 1);
m.get("Ada");      // 3
m.has("Zed");      // false
m.size;            // 2  (proprietà, non metodo!)
for (const [k, v] of m) { ... }
```

**Set**: valori **unici**.

```javascript
const s = new Set([1, 2, 2, 3]);   // Set(3) {1, 2, 3}
s.add(4); s.has(2); s.delete(1);
[...s]                            // torna array
```

# Esempio
```javascript
const visite = new Map();
for (const pagina of ["/", "/shop", "/"]) {
  visite.set(pagina, (visite.get(pagina) || 0) + 1);
}
console.log([...visite]);   // [ [ '/', 2 ], [ '/shop', 1 ] ]
```

# Esercizio
- `contaParole(testo)` deve restituire una `Map` parola → conteggio (minuscole, separate da spazi)
- `unici(lista)` deve restituire un array dei valori senza duplicati, nell'ordine di prima comparsa

Correggi i bug.

# Codice
```javascript
function contaParole(testo) {
  const conteggi = new Map();
  for (const p of testo.toLowerCase().split(" ")) {
    conteggi[p] = (conteggi[p] || 0) + 1;
  }
  return conteggi;
}

function unici(lista) {
  const s = new Set(lista);
  return s;
}
```

# Test
```javascript
const c = contaParole("Il gatto e il topo");
eq("conteggio il", c.get("il"), 2);
eq("dimensione", c.size, 4);
eq("unici", unici([3, 1, 3, 2, 1]), [3, 1, 2]);
```

# Suggerimenti
1. Su una `Map` non si usano le parentesi quadre: si usano `get` e `set`.
2. `unici` deve restituire un **array**: converti il Set con lo spread `[...s]`.

# Soluzione
```javascript
function contaParole(testo) {
  const conteggi = new Map();
  for (const p of testo.toLowerCase().split(" ")) {
    conteggi.set(p, (conteggi.get(p) || 0) + 1);
  }
  return conteggi;
}

function unici(lista) {
  const s = new Set(lista);
  return [...s];
}
```
