---
title: "Ordinare"
type: code
xp: 25
---

# Spiegazione
- `sorted(lista)` restituisce una **nuova** lista ordinata
- `lista.sort()` ordina **la lista stessa**
- `reverse=True` per l'ordine decrescente

```python
sorted([3, 1, 2])                 # [1, 2, 3]
sorted(["b", "a"], reverse=True)  # ['b', 'a']
```

# Esempio
```python
n = [5, 2, 9]
print(sorted(n), n)
```

# Esercizio
Definisci `podio(punteggi)`: restituisce i 3 punteggi più alti, dal più alto (la lista originale non va modificata).

# Codice
```python
# scrivi qui
```

# Test
```python
p = [40, 90, 10, 70, 85]
eq("podio", podio(p), [90, 85, 70])
eq("originale intatta", p, [40, 90, 10, 70, 85])
```

# Suggerimenti
1. `sorted(..., reverse=True)` non cambia l'originale.
2. Poi prendi i primi 3 con `[:3]`.

# Soluzione
```python
def podio(punteggi):
    return sorted(punteggi, reverse=True)[:3]
```
