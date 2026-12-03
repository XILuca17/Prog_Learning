---
title: "Pezzi di stringa: slicing"
type: code
xp: 25
---

# Spiegazione
Con `[inizio:fine]` prendi un **pezzo** (la fine è esclusa):

```python
s = "programmare"
s[0:3]    # 'pro'
s[3:]     # 'grammare' (fino alla fine)
s[:4]     # 'prog'
s[::-1]   # 'erammargorp' (al contrario)
```

# Esempio
```python
print("dragone"[:5])
```

# Esercizio
Definisci `codice(nome)`: le prime 3 lettere del nome seguite dalle ultime 2 (es. `"Leonardo"` → `"Leodo"`).

# Codice
```python
# scrivi qui
```

# Test
```python
eq("Leonardo", codice("Leonardo"), "Leodo")
eq("Pixel", codice("Pixel"), "Pixel")
```

# Suggerimenti
1. Le prime 3: `nome[:3]`.
2. Le ultime 2: `nome[-2:]`.

# Soluzione
```python
def codice(nome):
    return nome[:3] + nome[-2:]
```
