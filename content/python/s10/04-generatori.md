---
title: "Generatori: yield"
type: code
xp: 25
---

# Spiegazione
Una funzione con `yield` è un **generatore**: produce i valori **uno alla volta**, solo quando servono (utile per sequenze lunghe o infinite).

```python
def conta(n):
    i = 0
    while i < n:
        yield i
        i += 1

list(conta(3))   # [0, 1, 2]
```

# Esempio
```python
def pari():
    n = 0
    while True:
        yield n
        n += 2

g = pari()
print(next(g), next(g))
```

# Esercizio
Scrivi il generatore `fibonacci(n)` che produce i primi `n` numeri di Fibonacci (0, 1, 1, 2, 3, 5, …).

# Codice
```python
# scrivi qui
```

# Test
```python
eq("primi 7", list(fibonacci(7)), [0, 1, 1, 2, 3, 5, 8])
import types
check("è un generatore", isinstance(fibonacci(3), types.GeneratorType), "usa yield")
```

# Suggerimenti
1. Parti da `a, b = 0, 1`.
2. A ogni giro `yield a` e poi `a, b = b, a + b`.

# Soluzione
```python
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
```
