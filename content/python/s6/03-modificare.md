---
title: "Modificare un elemento"
type: code
xp: 25
---

# Spiegazione
Una lista si può **modificare** assegnando a una posizione:

```python
vite = [3, 3, 3]
vite[1] = 2      # [3, 2, 3]
```

Per sapere se un valore c'è: `"spada" in zaino`.

# Esempio
```python
punti = [10, 20, 30]
punti[0] += 5
print(punti)
```

# Esercizio
Definisci `colpisci(vite, i)`: toglie 1 alla vita in posizione `i` (senza scendere sotto 0) e restituisce la lista.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("colpo", colpisci([3, 3, 3], 1), [3, 2, 3])
eq("già a zero", colpisci([0, 1], 0), [0, 1])
```

# Suggerimenti
1. `vite[i] -= 1` toglie una vita.
2. Prima controlla `if vite[i] > 0:`.

# Soluzione
```python
def colpisci(vite, i):
    if vite[i] > 0:
        vite[i] -= 1
    return vite
```
