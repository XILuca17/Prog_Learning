---
title: "Spezzare e unire: split e join"
type: code
xp: 25
---

# Spiegazione
- `testo.split()` spezza in una **lista** di parole (`split(",")` usa la virgola come separatore)
- `"-".join(lista)` fa il contrario: unisce gli elementi con il separatore

```python
"a b c".split()         # ['a', 'b', 'c']
", ".join(["x", "y"])   # 'x, y'
```

# Esempio
```python
parole = "il gatto nero".split()
print(len(parole), "_".join(parole))
```

# Esercizio
Definisci `slug(titolo)`: tutto in minuscolo e le parole unite da trattini (`"Il Drago Rosso"` → `"il-drago-rosso"`).

# Codice
```python
# scrivi qui
```

# Test
```python
eq("titolo", slug("Il Drago Rosso"), "il-drago-rosso")
eq("spazi doppi", slug("  Bit  Farm "), "bit-farm")
```

# Suggerimenti
1. Prima `lower()`, poi `split()`.
2. `"-".join(...)` unisce le parole.

# Soluzione
```python
def slug(titolo):
    return "-".join(titolo.lower().split())
```
