---
title: Decoratori
type: order
xp: 35
---

# Spiegazione
Un **decoratore** è una funzione che prende una funzione e ne restituisce una versione "potenziata". Si applica con `@`:

```python
def urla(f):
    def nuova(*args, **kwargs):
        return f(*args, **kwargs).upper()
    return nuova

@urla
def saluta(nome):
    return f"ciao {nome}"

saluta("ada")   # 'CIAO ADA'
```

`@urla` sopra la funzione equivale a scrivere `saluta = urla(saluta)`.

I decoratori si usano per contare chiamate, misurare tempi, memorizzare risultati (cache), controllare permessi… La libreria standard ha `functools.lru_cache` e `functools.wraps`.

# Esempio
```python
from functools import lru_cache

@lru_cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80))   # velocissimo grazie alla cache
```

# Esercizio
Riordina le righe del decoratore `conta_chiamate`, che aggiunge alla funzione un attributo `chiamate` con il numero di volte in cui è stata chiamata.

# Codice
```python
def conta_chiamate(f):
    def involucro(*args, **kwargs):
        involucro.chiamate += 1
        return f(*args, **kwargs)
    involucro.chiamate = 0
    return involucro
```

# Test
```python
@conta_chiamate
def somma(a, b):
    return a + b

eq("inizio", somma.chiamate, 0)
eq("risultato invariato", somma(2, 3), 5)
somma(1, 1)
eq("due chiamate", somma.chiamate, 2)
```

# Suggerimenti
1. La funzione interna `involucro` è definita dentro `conta_chiamate`: prima incrementa, poi chiama `f`.
2. Dopo aver definito `involucro` (stesso rientro del suo `def`), si inizializza il contatore a 0.
3. Per ultimo, il decoratore restituisce `involucro`.

# Soluzione
```python
def conta_chiamate(f):
    def involucro(*args, **kwargs):
        involucro.chiamate += 1
        return f(*args, **kwargs)
    involucro.chiamate = 0
    return involucro
```
