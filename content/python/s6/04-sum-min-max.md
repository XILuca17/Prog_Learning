---
title: "Funzioni utili sulle liste"
type: code
xp: 25
---

# Spiegazione
Python ha funzioni pronte per le liste di numeri:

```python
voti = [7, 9, 6]
sum(voti)   # 22
min(voti)   # 6
max(voti)   # 9
```

La media è `sum(voti) / len(voti)`.

# Esempio
```python
oro = [30, 10, 50]
print(max(oro) - min(oro))
```

# Esercizio
Definisci `media_senza_estremi(voti)`: la media dei voti dopo aver tolto un minimo e un massimo (la lista ha almeno 3 voti).

# Codice
```python
# scrivi qui
```

# Test
```python
eq("4 voti", media_senza_estremi([5, 8, 7, 10]), 7.5)
eq("3 voti", media_senza_estremi([1, 6, 9]), 6)
```

# Suggerimenti
1. La somma senza estremi è `sum(voti) - min(voti) - max(voti)`.
2. Gli elementi rimasti sono `len(voti) - 2`.

# Soluzione
```python
def media_senza_estremi(voti):
    return (sum(voti) - min(voti) - max(voti)) / (len(voti) - 2)
```
