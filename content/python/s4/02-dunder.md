---
title: Metodi speciali
type: fill
xp: 30
---

# Spiegazione
I **metodi speciali** (detti "dunder", da *double underscore*) permettono ai tuoi oggetti di funzionare con gli operatori e le funzioni di Python:

| Metodo | Si attiva con |
|---|---|
| `__str__` | `str(obj)`, `print(obj)` |
| `__repr__` | rappresentazione per programmatori |
| `__eq__` | `a == b` |
| `__lt__` | `a < b` (serve anche a `sorted`) |
| `__add__` | `a + b` |
| `__len__` | `len(obj)` |
| `__contains__` | `x in obj` |

# Esempio
```python
class Moneta:
    def __init__(self, valore):
        self.valore = valore
    def __add__(self, altra):
        return Moneta(self.valore + altra.valore)
    def __str__(self):
        return f"{self.valore} €"

print(Moneta(2) + Moneta(3))   # 5 €
```

# Esercizio
Completa la classe `Vettore` (un vettore 2D) in modo che si possa sommare con `+`, confrontare con `==`, stampare come `"(x, y)"` e misurare con `len` (la lunghezza arrotondata all'intero).

# Codice
```python
import math

class Vettore:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def ___(self, altro):
        return Vettore(self.x + altro.x, self.y + altro.y)

    def ___(self, altro):
        return self.x == altro.x and self.y == altro.y

    def ___(self):
        return f"({self.x}, {self.y})"

    def ___(self):
        return round(math.hypot(self.x, self.y))
```

# Test
```python
a = Vettore(1, 2)
b = Vettore(3, 4)
eq("somma", str(a + b), "(4, 6)")
check("uguaglianza", Vettore(1, 2) == Vettore(1, 2))
check("diversi", not (a == b))
eq("lunghezza", len(b), 5)
```

# Suggerimenti
1. La somma con `+` chiama `__add__`.
2. `==` chiama `__eq__`, `str()` chiama `__str__`.
3. `len()` chiama `__len__` (che deve restituire un intero).

# Soluzione
```python
import math

class Vettore:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, altro):
        return Vettore(self.x + altro.x, self.y + altro.y)

    def __eq__(self, altro):
        return self.x == altro.x and self.y == altro.y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __len__(self):
        return round(math.hypot(self.x, self.y))
```
