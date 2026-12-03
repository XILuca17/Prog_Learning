---
title: "Funzioni che usano altre funzioni"
type: code
xp: 25
---

# Spiegazione
Una funzione può chiamarne altre: così si spezza un problema grande in pezzi piccoli.

```python
def quadrato(x):
    return x * x

def somma_quadrati(a, b):
    return quadrato(a) + quadrato(b)
```

# Esempio
```python
def iva(p):
    return p * 0.22

def totale(p):
    return p + iva(p)
```

# Esercizio
Definisci `ipotenusa(a, b)` usando la funzione `quadrato` già scritta: restituisce la radice di `a² + b²` (la radice quadrata è `** 0.5`).

# Codice
```python
def quadrato(x):
    return x * x


def ipotenusa(a, b):
    # scrivi qui
    pass
```

# Test
```python
eq("3 e 4", ipotenusa(3, 4), 5)
eq("5 e 12", ipotenusa(5, 12), 13)
```

# Suggerimenti
1. Usa `quadrato(a) + quadrato(b)`.
2. Poi elevi alla 0.5: `(…) ** 0.5`.

# Soluzione
```python
def quadrato(x):
    return x * x


def ipotenusa(a, b):
    return (quadrato(a) + quadrato(b)) ** 0.5
```
