---
title: "Metodi"
type: code
xp: 25
---

# Spiegazione
I **metodi** sono funzioni dentro la classe: lavorano sui dati dell'oggetto tramite `self`.

```python
class Conto:
    def __init__(self):
        self.saldo = 0
    def deposita(self, x):
        self.saldo += x
```

# Esempio
```python
class Contatore:
    def __init__(self):
        self.n = 0
    def clic(self):
        self.n += 1

c = Contatore()
c.clic()
print(c.n)
```

# Esercizio
Crea la classe `Eroe` con `__init__(self, nome)` (vita 100) e il metodo `colpito(danno)` che toglie vita (minimo 0) e restituisce la vita rimasta.

# Codice
```python
# scrivi qui
```

# Test
```python
e = Eroe("Ada")
eq("colpo", e.colpito(30), 70)
eq("minimo 0", e.colpito(500), 0)
```

# Suggerimenti
1. Nel metodo usa `self.vita`.
2. `self.vita = max(0, self.vita - danno)`

# Soluzione
```python
class Eroe:
    def __init__(self, nome):
        self.nome = nome
        self.vita = 100

    def colpito(self, danno):
        self.vita = max(0, self.vita - danno)
        return self.vita
```
