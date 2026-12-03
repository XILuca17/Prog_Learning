---
title: "Divisione intera e resto"
type: code
xp: 25
---

# Spiegazione
Oltre a `+ - * /` Python ha:

| Operatore | Significato | Esempio |
|---|---|---|
| `/` | divisione (con la virgola) | `7 / 2` → `3.5` |
| `//` | divisione intera | `7 // 2` → `3` |
| `%` | resto | `7 % 2` → `1` |
| `**` | potenza | `2 ** 3` → `8` |

# Esempio
```python
print(17 // 5, 17 % 5)  # 3 2
```

# Esercizio
`100` minuti: calcola le ore piene nella variabile `ore` e i minuti avanzati nella variabile `minuti`, usando `//` e `%`.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("ore", ore, 1)
eq("minuti", minuti, 40)
```

# Suggerimenti
1. Un'ora ha 60 minuti.
2. `ore = 100 // 60` e `minuti = 100 % 60`

# Soluzione
```python
tot = 100
ore = tot // 60
minuti = tot % 60
```
