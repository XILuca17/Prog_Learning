---
title: "Resto e potenza"
type: code
xp: 25
---

# Spiegazione
Oltre a `+ - * /`:

| Operatore | Significato | Esempio |
|---|---|---|
| `%` | resto | `17 % 5` → `2` |
| `**` | potenza | `2 ** 3` → `8` |
| `Math.floor(x)` | arrotonda in giù | `Math.floor(17 / 5)` → `3` |

# Esempio
```javascript
console.log(17 % 5, Math.floor(17 / 5));
```

# Esercizio
`totale = 100` minuti: calcola le ore piene in `ore` (usa `Math.floor`) e i minuti avanzati in `minuti` (usa `%`).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("ore", ore, 1);
eq("minuti", minuti, 40);
```

# Suggerimenti
1. Un'ora ha 60 minuti.
2. `Math.floor(totale / 60)` e `totale % 60`.

# Soluzione
```javascript
const totale = 100;
const ore = Math.floor(totale / 60);
const minuti = totale % 60;
```
