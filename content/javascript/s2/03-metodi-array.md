---
title: I metodi degli array
type: fill
xp: 30
---

# Spiegazione
Gli array hanno metodi per quasi tutto:

| Metodo | Restituisce |
|---|---|
| `find(f)` | il primo elemento che soddisfa `f` (o `undefined`) |
| `findIndex(f)` | la sua posizione (o -1) |
| `some(f)` / `every(f)` | `true` se almeno uno / tutti soddisfano `f` |
| `includes(x)` | `true` se `x` è presente |
| `sort(confronto)` | ordina **sul posto** |
| `slice(a, b)` | una copia di una parte |
| `flat()` / `flatMap(f)` | appiattisce |

Attenzione: `sort()` senza argomenti ordina come **testo** (`[10, 9, 1].sort()` → `[1, 10, 9]`)! Per i numeri serve `sort((a, b) => a - b)`.

# Esempio
```javascript
const v = [5, 12, 8];
console.log(v.find((n) => n > 6), v.some((n) => n > 10), v.every((n) => n > 1));
// 12 true true
```

# Esercizio
Completa le funzioni sull'inventario (un array di oggetti `{ nome, peso }`):

# Codice
```javascript
const cerca = (inv, nome) => inv.___((o) => o.nome === nome);
const tuttiLeggeri = (inv) => inv.___((o) => o.peso < 5);
const ordinaPerPeso = (inv) => [...inv].sort((a, b) => a.peso ___ b.peso);
const nomi = (inv) => inv.map((o) => o.nome).___(", ");
```

# Test
```javascript
const inv = [{ nome: "spada", peso: 8 }, { nome: "pozione", peso: 1 }, { nome: "mappa", peso: 1 }];
eq("cerca", cerca(inv, "mappa"), { nome: "mappa", peso: 1 });
eq("cerca inesistente", cerca(inv, "drago"), undefined);
eq("tutti leggeri", tuttiLeggeri(inv), false);
eq("leggeri dopo", tuttiLeggeri(inv.slice(1)), true);
eq("ordina", ordinaPerPeso(inv).map((o) => o.peso), [1, 1, 8]);
eq("originale intatto", inv[0].nome, "spada");
eq("nomi", nomi(inv), "spada, pozione, mappa");
```

# Suggerimenti
1. Per trovare il primo elemento si usa `find`; per controllare **tutti** gli elementi `every`.
2. Per l'ordine crescente il confronto è `a.peso - b.peso`.
3. Per unire un array in una stringa: `join`.

# Soluzione
```javascript
const cerca = (inv, nome) => inv.find((o) => o.nome === nome);
const tuttiLeggeri = (inv) => inv.every((o) => o.peso < 5);
const ordinaPerPeso = (inv) => [...inv].sort((a, b) => a.peso - b.peso);
const nomi = (inv) => inv.map((o) => o.nome).join(", ");
```
