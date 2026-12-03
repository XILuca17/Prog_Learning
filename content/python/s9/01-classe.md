---
title: "Una classe e i suoi oggetti"
type: code
xp: 25
---

# Spiegazione
Una **classe** è uno stampo per creare **oggetti** con i loro dati. `__init__` prepara ogni nuovo oggetto; `self` è l'oggetto stesso:

```python
class Eroe:
    def __init__(self, nome):
        self.nome = nome
        self.vita = 100

ada = Eroe("Ada")
print(ada.nome, ada.vita)
```

# Esempio
```python
class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

p = Punto(3, 4)
print(p.x)
```

# Esercizio
Crea la classe `Pozione` con `__init__(self, nome, potenza)` che salva i due valori, e l'attributo `usata` che parte da `False`.

# Codice
```python
# scrivi qui
```

# Test
```python
p = Pozione("cura", 20)
eq("nome", p.nome, "cura")
eq("potenza", p.potenza, 20)
eq("non usata", p.usata, False)
```

# Suggerimenti
1. `def __init__(self, nome, potenza):`
2. Salva con `self.nome = nome` ecc., e `self.usata = False`.

# Soluzione
```python
class Pozione:
    def __init__(self, nome, potenza):
        self.nome = nome
        self.potenza = potenza
        self.usata = False
```
