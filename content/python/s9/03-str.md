---
title: "Descrivere un oggetto: __str__"
type: code
xp: 25
---

# Spiegazione
`__str__` dice come **stampare** un oggetto con `print` o `str()`:

```python
class Carta:
    def __init__(self, valore, seme):
        self.valore, self.seme = valore, seme
    def __str__(self):
        return f"{self.valore} di {self.seme}"
```

# Esempio
```python
class Moneta:
    def __init__(self, v):
        self.v = v
    def __str__(self):
        return f"{self.v} oro"

print(Moneta(5))
```

# Esercizio
Crea la classe `Mostro` con `nome` e `livello`, e `__str__` che restituisce ad esempio `Slime (lv 3)`.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("stampa", str(Mostro("Slime", 3)), "Slime (lv 3)")
```

# Suggerimenti
1. `def __str__(self): return ...`
2. Usa una f-string con `self.nome` e `self.livello`.

# Soluzione
```python
class Mostro:
    def __init__(self, nome, livello):
        self.nome = nome
        self.livello = livello

    def __str__(self):
        return f"{self.nome} (lv {self.livello})"
```
