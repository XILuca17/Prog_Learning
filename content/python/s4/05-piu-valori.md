---
title: "Restituire più valori"
type: code
xp: 25
---

# Spiegazione
Una funzione può restituire **più valori** separati da virgole (diventano una *tupla*). Chi la chiama può "spacchettarli":

```python
def min_max(a, b):
    if a < b:
        return a, b
    return b, a

piccolo, grande = min_max(8, 3)
```

# Esempio
```python
def divisione(a, b):
    return a // b, a % b

q, r = divisione(17, 5)
print(q, r)
```

# Esercizio
Definisci `statistiche(numeri)` che restituisce **tre valori**: il minimo, il massimo e la somma della lista (puoi usare `min`, `max`, `sum`).

# Codice
```python
# scrivi qui
```

# Test
```python
mn, mx, s = statistiche([4, 9, 1])
eq("minimo", mn, 1)
eq("massimo", mx, 9)
eq("somma", s, 14)
```

# Suggerimenti
1. `min(lista)`, `max(lista)`, `sum(lista)`.
2. `return min(numeri), max(numeri), sum(numeri)`

# Soluzione
```python
def statistiche(numeri):
    return min(numeri), max(numeri), sum(numeri)
```
