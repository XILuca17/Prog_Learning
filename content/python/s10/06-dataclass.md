---
title: "Classi di dati: dataclass"
type: code
xp: 25
---

# Spiegazione
`@dataclass` scrive per te `__init__`, `__repr__` e il confronto `==`, partendo dagli attributi con il loro tipo:

```python
from dataclasses import dataclass

@dataclass
class Punto:
    x: int
    y: int = 0

Punto(1) == Punto(1, 0)   # True
```

# Esempio
```python
from dataclasses import dataclass

@dataclass
class Gemma:
    colore: str
    valore: int

print(Gemma("rubino", 50))
```

# Esercizio
Crea la dataclass `Oggetto` con `nome` (str), `prezzo` (int) e `quantita` (int, predefinito 1), e il metodo `totale()` che restituisce prezzo × quantità.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("totale", Oggetto("pozione", 5, 3).totale(), 15)
eq("predefinito", Oggetto("mappa", 12).quantita, 1)
eq("confronto", Oggetto("a", 1), Oggetto("a", 1, 1))
```

# Suggerimenti
1. `from dataclasses import dataclass` e `@dataclass` sopra la classe.
2. Attributi con il tipo: `quantita: int = 1`.

# Soluzione
```python
from dataclasses import dataclass


@dataclass
class Oggetto:
    nome: str
    prezzo: int
    quantita: int = 1

    def totale(self):
        return self.prezzo * self.quantita
```
