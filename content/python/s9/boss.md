---
title: "Boss: l'arena degli oggetti"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono oggetti. Costruisci le classi una fase alla volta.

# Esempio
```python
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```python
# scrivi qui
```

# Fase 1
Crea `Combattente` con `nome`, `vita` e `forza` (dal costruttore), il metodo `vivo()` e il metodo `colpisci(altro)` che toglie `forza` alla vita dell'altro (minimo 0).

# Test 1
```python
a = Combattente("A", 30, 10)
b = Combattente("B", 15, 4)
a.colpisci(b)
eq("colpo", b.vita, 5)
a.colpisci(b)
eq("minimo 0", b.vita, 0)
eq("sconfitto", b.vivo(), False)
```

# Suggerimenti 1
1. `altro.vita = max(0, altro.vita - self.forza)`
2. `vivo` restituisce `self.vita > 0`.

# Fase 2
Crea `Golem(Combattente)` che subisce **metà** dei danni: aggiungi a `Combattente` un metodo `subisci(danno)` usato da `colpisci`, e ridefiniscilo nel Golem.

# Test 2
```python
g = Golem("G", 40, 3)
Combattente("X", 10, 10).colpisci(g)
eq("metà danno", g.vita, 35)
```

# Suggerimenti 2
1. `colpisci` chiama `altro.subisci(self.forza)`.
2. Nel Golem: `super().subisci(danno // 2)`.

# Fase 3
Aggiungi `__str__` a `Combattente` (`"A: 30 PV"`) e la funzione `duello(a, b)` che li fa colpire a turno (prima `a`) finché uno cade e restituisce il nome del vincitore.

# Test 3
```python
eq("stampa", str(Combattente("A", 30, 1)), "A: 30 PV")
eq("duello", duello(Combattente("Ada", 20, 8), Combattente("Bob", 30, 5)), "Ada")
```

# Suggerimenti 3
1. Un `while a.vivo() and b.vivo():` con due colpi per giro (controlla dopo il primo).
2. Restituisci `a.nome if a.vivo() else b.nome`.

# Suggerimenti
1. `altro.vita = max(0, altro.vita - self.forza)`
2. `vivo` restituisce `self.vita > 0`.

# Soluzione
```python
class Combattente:
    def __init__(self, nome, vita, forza):
        self.nome = nome
        self.vita = vita
        self.forza = forza

    def vivo(self):
        return self.vita > 0

    def subisci(self, danno):
        self.vita = max(0, self.vita - danno)

    def colpisci(self, altro):
        altro.subisci(self.forza)

    def __str__(self):
        return f"{self.nome}: {self.vita} PV"


class Golem(Combattente):
    def subisci(self, danno):
        super().subisci(danno // 2)


def duello(a, b):
    while a.vivo() and b.vivo():
        a.colpisci(b)
        if b.vivo():
            b.colpisci(a)
    return a.nome if a.vivo() else b.nome
```
