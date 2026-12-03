---
title: "Liste di liste"
type: code
xp: 25
---

# Spiegazione
Una lista può contenere altre liste: è una **griglia** (matrice). Si usano due indici: `[riga][colonna]`.

```python
mappa = [[0, 1], [1, 0]]
mappa[0][1]    # 1
for riga in mappa:
    print(riga)
```

# Esempio
```python
griglia = [[1, 2, 3], [4, 5, 6]]
print(griglia[1][2])
```

# Esercizio
Definisci `somma_righe(griglia)`: restituisce la lista delle somme di ogni riga.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("somme", somma_righe([[1, 2], [3, 4], [5]]), [3, 7, 5])
```

# Suggerimenti
1. Ogni riga è una lista: `sum(riga)`.
2. Una comprehension: `[sum(riga) for riga in griglia]`.

# Soluzione
```python
def somma_righe(griglia):
    return [sum(riga) for riga in griglia]
```
