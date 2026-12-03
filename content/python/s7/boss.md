---
title: "Boss: il bibliotecario oscuro"
type: boss
xp: 120
---

# Spiegazione
Il bibliotecario archivia tutto in dizionari e insiemi.

# Esempio
```python
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```python
# scrivi qui
```

# Fase 1
Scrivi `inventario(oggetti)`: un dizionario oggetto → quantità a partire dalla lista `oggetti`.

# Test 1
```python
eq("inventario", inventario(["spada", "pozione", "pozione"]), {"spada": 1, "pozione": 2})
```

# Suggerimenti 1
1. Conta con `get`.
2. `inv[o] = inv.get(o, 0) + 1`

# Fase 2
Scrivi `piu_frequente(oggetti)`: l'oggetto più presente (a parità, il primo in ordine alfabetico).

# Test 2
```python
eq("frequente", piu_frequente(["b", "a", "b", "a", "c"]), "a")
```

# Suggerimenti 2
1. Usa `inventario`.
2. Scorri le chiavi ordinate e tieni la migliore.

# Fase 3
Scrivi `mancanti(richiesti, posseduti)`: la lista ordinata degli oggetti richiesti che non possiedi.

# Test 3
```python
eq("mancanti", mancanti(["mappa", "corda", "torcia"], ["corda"]), ["mappa", "torcia"])
```

# Suggerimenti 3
1. Differenza tra set: `set(richiesti) - set(posseduti)`.
2. Poi `sorted(...)`.

# Suggerimenti
1. Conta con `get`.
2. `inv[o] = inv.get(o, 0) + 1`

# Soluzione
```python
def inventario(oggetti):
    inv = {}
    for o in oggetti:
        inv[o] = inv.get(o, 0) + 1
    return inv


def piu_frequente(oggetti):
    inv = inventario(oggetti)
    migliore = None
    for o in sorted(inv):
        if migliore is None or inv[o] > inv[migliore]:
            migliore = o
    return migliore


def mancanti(richiesti, posseduti):
    return sorted(set(richiesti) - set(posseduti))
```
