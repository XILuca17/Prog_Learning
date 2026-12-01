---
title: Dataclass
type: order
xp: 30
---

# Spiegazione
Le **dataclass** creano automaticamente `__init__`, `__repr__` e `__eq__` per le classi che servono soprattutto a contenere dati:

```python
from dataclasses import dataclass, field

@dataclass
class Prodotto:
    nome: str
    prezzo: float
    tag: list = field(default_factory=list)   # mai usare [] come default!

p = Prodotto("Pozione", 5.0)
print(p)                          # Prodotto(nome='Pozione', prezzo=5.0, tag=[])
print(p == Prodotto("Pozione", 5.0))   # True
```

- `@dataclass(frozen=True)` le rende immutabili (e quindi utilizzabili nei set)
- `@dataclass(order=True)` aggiunge i confronti `<`, `>`… nell'ordine dei campi

# Esempio
```python
@dataclass(order=True)
class Voto:
    punti: int
    nome: str

print(sorted([Voto(7, "Bob"), Voto(9, "Ada")])[0].nome)   # Bob
```

# Esercizio
Riordina le righe: la dataclass ordinabile `Carta` ha `valore` e `seme`, e una proprietà `nome` che restituisce ad esempio `"7 di cuori"`.

# Codice
```python
from dataclasses import dataclass

@dataclass(order=True)
class Carta:
    valore: int
    seme: str

    @property
    def nome(self):
        return f"{self.valore} di {self.seme}"
```

# Test
```python
eq("nome", Carta(7, "cuori").nome, "7 di cuori")
check("uguaglianza automatica", Carta(1, "fiori") == Carta(1, "fiori"))
eq("ordinamento", [c.valore for c in sorted([Carta(9, "picche"), Carta(2, "cuori")])], [2, 9])
```

# Suggerimenti
1. Prima l'import, poi il decoratore `@dataclass(order=True)` subito sopra la classe.
2. I campi con il tipo vengono prima della proprietà.
3. `@property` va subito sopra il `def nome`.

# Soluzione
```python
from dataclasses import dataclass

@dataclass(order=True)
class Carta:
    valore: int
    seme: str

    @property
    def nome(self):
        return f"{self.valore} di {self.seme}"
```
