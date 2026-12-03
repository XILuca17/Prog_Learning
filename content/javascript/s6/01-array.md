---
title: "Creare un array"
type: code
xp: 25
---

# Spiegazione
Un **array** contiene più valori in ordine, tra parentesi quadre:

```javascript
const zaino = ["spada", "pozione", "mappa"];
zaino[0];              // "spada"
zaino.length;          // 3
zaino.at(-1);          // "mappa"
```

# Esempio
```javascript
const numeri = [4, 8, 15];
console.log(numeri[1], numeri.length);
```

# Esercizio
Crea l'array `pianeti` con `"Mercurio"`, `"Venere"` e `"Terra"`, poi la costante `ultimo` con l'ultimo elemento (usando un indice, non scrivendo il nome).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("pianeti", pianeti, ["Mercurio", "Venere", "Terra"]);
eq("ultimo", ultimo, "Terra");
```

# Suggerimenti
1. Gli elementi tra `[ ]`, separati da virgole.
2. L'ultimo è `pianeti[pianeti.length - 1]` o `pianeti.at(-1)`.

# Soluzione
```javascript
const pianeti = ["Mercurio", "Venere", "Terra"];
const ultimo = pianeti[pianeti.length - 1];
```
