---
title: "Riutilizzare il padre: super()"
type: code
xp: 25
---

# Spiegazione
Con `super()` una sottoclasse chiama il metodo della classe **madre**, per esempio per riusare il suo `__init__` e aggiungere qualcosa:

```python
class Mago(Eroe):
    def __init__(self, nome):
        super().__init__(nome)   # nome e vita come un Eroe
        self.mana = 50
```

# Esempio
```python
class A:
    def saluta(self):
        return "ciao"

class B(A):
    def saluta(self):
        return super().saluta() + "!"

print(B().saluta())
```

# Esercizio
Data la classe `Eroe` (già scritta), crea `Mago(Eroe)` che con `super()` riusa l'`__init__` e aggiunge `mana = 50`, e il metodo `incanta(costo)` che toglie mana e restituisce il mana rimasto.

# Codice
```python
class Eroe:
    def __init__(self, nome):
        self.nome = nome
        self.vita = 100


# scrivi qui la classe Mago
```

# Test
```python
m = Mago("Merlo")
eq("nome ereditato", m.nome, "Merlo")
eq("vita ereditata", m.vita, 100)
eq("incantesimo", m.incanta(20), 30)
```

# Suggerimenti
1. `super().__init__(nome)` nel costruttore del Mago.
2. Poi `self.mana = 50`.

# Soluzione
```python
class Eroe:
    def __init__(self, nome):
        self.nome = nome
        self.vita = 100


class Mago(Eroe):
    def __init__(self, nome):
        super().__init__(nome)
        self.mana = 50

    def incanta(self, costo):
        self.mana -= costo
        return self.mana
```
