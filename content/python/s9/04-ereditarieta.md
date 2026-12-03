---
title: "Ereditarietà"
type: code
xp: 25
---

# Spiegazione
Una classe può **ereditare** da un'altra: riceve tutti i suoi metodi e può aggiungerne o **ridefinirne** alcuni.

```python
class Animale:
    def verso(self):
        return "..."

class Gatto(Animale):
    def verso(self):
        return "miao"
```

# Esempio
```python
class Veicolo:
    def ruote(self):
        return 4

class Bici(Veicolo):
    def ruote(self):
        return 2

print(Bici().ruote())
```

# Esercizio
Data la classe `Arma` (già scritta), crea `Spada` che eredita da `Arma` e ridefinisce `danno()` per restituire 10, e `Arco` che restituisce 6.

# Codice
```python
class Arma:
    def danno(self):
        return 1

    def descrivi(self):
        return f"danno {self.danno()}"


# scrivi qui Spada e Arco
```

# Test
```python
eq("spada", Spada().danno(), 10)
eq("arco", Arco().descrivi(), "danno 6")
check("Spada è un'Arma", isinstance(Spada(), Arma))
```

# Suggerimenti
1. `class Spada(Arma):` e dentro `def danno(self): return 10`.
2. `descrivi` è ereditato: non va riscritto.

# Soluzione
```python
class Arma:
    def danno(self):
        return 1

    def descrivi(self):
        return f"danno {self.danno()}"


class Spada(Arma):
    def danno(self):
        return 10


class Arco(Arma):
    def danno(self):
        return 6
```
