---
title: "Inizio, fine e passo"
type: code
xp: 25
---

# Spiegazione
`range` accetta fino a tre numeri: `range(inizio, fine, passo)`. La **fine è esclusa**:

```python
range(1, 6)        # 1 2 3 4 5
range(0, 10, 2)    # 0 2 4 6 8
range(5, 0, -1)    # 5 4 3 2 1
```

# Esempio
```python
for n in range(10, 31, 10):
    print(n)   # 10 20 30
```

# Esercizio
Stampa il conto alla rovescia `10 8 6 4 2`, un numero per riga, usando `range` con il passo.

# Codice
```python
# scrivi qui
```

# Test
```python
check("10 8 6 4 2", OUTPUT.split() == ["10", "8", "6", "4", "2"], "attesi 10 8 6 4 2")
```

# Suggerimenti
1. Il passo è negativo: si scende di 2.
2. `range(10, 0, -2)`: la fine (0) è esclusa.

# Soluzione
```python
for n in range(10, 0, -2):
    print(n)
```
