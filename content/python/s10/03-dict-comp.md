---
title: "Dizionari in una riga"
type: code
xp: 25
---

# Spiegazione
Anche i dizionari hanno la comprehension:

```python
quadrati = {n: n * n for n in range(4)}      # {0: 0, 1: 1, 2: 4, 3: 9}
lunghezze = {p: len(p) for p in parole}
```

# Esempio
```python
prezzi = {"a": 10, "b": 20}
print({k: v * 2 for k, v in prezzi.items()})
```

# Esercizio
Definisci `scontati(prezzi, percentuale)`: un nuovo dizionario con ogni prezzo scontato della percentuale, usando una comprehension.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("sconto 50", scontati({"spada": 40, "arco": 20}, 50), {"spada": 20, "arco": 10})
```

# Suggerimenti
1. `{k: … for k, v in prezzi.items()}`
2. Il prezzo scontato è `v * (100 - percentuale) / 100`.

# Soluzione
```python
def scontati(prezzi, percentuale):
    return {k: v * (100 - percentuale) / 100 for k, v in prezzi.items()}
```
