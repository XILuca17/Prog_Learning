---
title: Generatori e yield
type: fill
xp: 35
---

# Spiegazione
Un **generatore** è una funzione che usa `yield` invece di `return`: produce i valori **uno alla volta**, solo quando servono, senza tenere tutto in memoria.

```python
def conto_alla_rovescia(n):
    while n > 0:
        yield n
        n -= 1

for x in conto_alla_rovescia(3):
    print(x)          # 3, 2, 1
```

- ogni `yield` "mette in pausa" la funzione; riprende al valore successivo
- `next(gen)` chiede il prossimo valore
- un generatore può essere **infinito**: si prende solo quello che serve
- le **espressioni generatrici** sono come le comprehension ma con le tonde: `(x * x for x in range(10**9))`

# Esempio
```python
from itertools import islice

def numeri_pari():
    n = 0
    while True:
        yield n
        n += 2

print(list(islice(numeri_pari(), 5)))   # [0, 2, 4, 6, 8]
```

# Esercizio
Completa il generatore infinito `fibonacci()` e la funzione `primi_n(gen, n)`, che restituisce la lista dei primi `n` valori di un generatore usando `next`.

# Codice
```python
def fibonacci():
    a, b = 0, 1
    while True:
        ___ a
        a, b = b, a + b

def primi_n(gen, n):
    return [___(gen) for _ in range(n)]

def quadrati_fino_a(limite):
    return sum(x * x for x in ___(1, limite + 1))
```

# Test
```python
eq("fibonacci", primi_n(fibonacci(), 8), [0, 1, 1, 2, 3, 5, 8, 13])
g = fibonacci()
next(g)
eq("riprende da dove era", primi_n(g, 3), [1, 1, 2])
eq("quadrati fino a 3", quadrati_fino_a(3), 14)
```

# Suggerimenti
1. La parola che "consegna" un valore e mette in pausa la funzione è `yield`.
2. Per chiedere il valore successivo a un generatore si usa `next`.
3. Per contare da 1 a `limite` serve `range`.

# Soluzione
```python
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

def primi_n(gen, n):
    return [next(gen) for _ in range(n)]

def quadrati_fino_a(limite):
    return sum(x * x for x in range(1, limite + 1))
```
