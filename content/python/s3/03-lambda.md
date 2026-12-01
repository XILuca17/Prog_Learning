---
title: Lambda, map e filter
type: fill
xp: 30
---

# Spiegazione
Le funzioni in Python sono **oggetti**: si possono mettere in variabili, passare ad altre funzioni e restituire.

- `lambda x: x * 2` è una funzione anonima di una riga
- `map(f, sequenza)` applica `f` a ogni elemento
- `filter(f, sequenza)` tiene gli elementi per cui `f` è vera
- `functools.reduce(f, sequenza, iniziale)` combina tutto in un valore

`map` e `filter` restituiscono **iteratori**: per vederli come lista si usa `list(...)`.

# Esempio
```python
numeri = [1, 2, 3, 4]
print(list(map(lambda n: n * 10, numeri)))        # [10, 20, 30, 40]
print(list(filter(lambda n: n % 2, numeri)))      # [1, 3]
```

# Esercizio
Completa `componi(f, g)`, che restituisce una nuova funzione che applica prima `g` e poi `f`, e `applica_tutte(funzioni, x)`, che restituisce la lista dei risultati di ogni funzione applicata a `x`.

# Codice
```python
from functools import reduce

def componi(f, g):
    return ___ x: f(g(x))

def applica_tutte(funzioni, x):
    return list(___(lambda f: f(x), funzioni))

def somma_quadrati_pari(numeri):
    pari = ___(lambda n: n % 2 == 0, numeri)
    return reduce(lambda acc, n: acc + n * n, pari, ___)
```

# Test
```python
doppio = lambda n: n * 2
piu_uno = lambda n: n + 1
eq("componi", componi(doppio, piu_uno)(5), 12)
eq("componi al contrario", componi(piu_uno, doppio)(5), 11)
eq("applica tutte", applica_tutte([doppio, piu_uno, str], 7), [14, 8, "7"])
eq("somma quadrati pari", somma_quadrati_pari([1, 2, 3, 4]), 20)
eq("nessun pari", somma_quadrati_pari([1, 3]), 0)
```

# Suggerimenti
1. Per creare una funzione anonima si usa la parola `lambda`.
2. Per applicare una funzione a ogni elemento serve `map`; per filtrare `filter`.
3. La somma parte da `0`.

# Soluzione
```python
from functools import reduce

def componi(f, g):
    return lambda x: f(g(x))

def applica_tutte(funzioni, x):
    return list(map(lambda f: f(x), funzioni))

def somma_quadrati_pari(numeri):
    pari = filter(lambda n: n % 2 == 0, numeri)
    return reduce(lambda acc, n: acc + n * n, pari, 0)
```
