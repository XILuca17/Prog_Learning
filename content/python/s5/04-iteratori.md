---
title: Il protocollo degli iteratori
type: bug
xp: 35
---

# Spiegazione
Il ciclo `for` funziona con qualsiasi oggetto **iterabile**. Dietro le quinte:

1. chiama `iter(oggetto)`, che invoca `__iter__` e restituisce un **iteratore**
2. chiama ripetutamente `next(iteratore)`, che invoca `__next__`
3. si ferma quando `__next__` solleva `StopIteration`

Puoi rendere iterabili le tue classi:

```python
class Ripeti:
    def __init__(self, valore, volte):
        self.valore, self.volte = valore, volte
    def __iter__(self):
        for _ in range(self.volte):
            yield self.valore          # il modo più semplice: __iter__ come generatore
```

# Esempio
```python
it = iter([1, 2])
print(next(it), next(it))   # 1 2
# next(it) ora solleverebbe StopIteration
```

# Esercizio
La classe `Intervallo(inizio, fine, passo)` dovrebbe funzionare come un `range` personale (fine esclusa) e poter essere percorsa **più volte**. Correggi i bug.

# Codice
```python
class Intervallo:
    def __init__(self, inizio, fine, passo=1):
        self.inizio = inizio
        self.fine = fine
        self.passo = passo
        self.corrente = inizio

    def __iter__(self):
        return self

    def __next__(self):
        if self.corrente > self.fine:
            raise StopIteration
        valore = self.corrente
        self.corrente += self.passo
        return valore
```

# Test
```python
r = Intervallo(1, 7, 2)
eq("prima volta", list(r), [1, 3, 5])
eq("seconda volta", list(r), [1, 3, 5])
eq("vuoto", list(Intervallo(5, 5)), [])
eq("somma", sum(Intervallo(0, 4)), 6)
```

# Suggerimenti
1. La fine è esclusa: quando `corrente` è **uguale** a `fine` bisogna già fermarsi.
2. Se `__iter__` restituisce `self`, lo stato `corrente` resta "consumato" dopo il primo giro. Fai sì che `__iter__` restituisca ogni volta un iteratore nuovo, per esempio scrivendolo come generatore con `yield`.

# Soluzione
```python
class Intervallo:
    def __init__(self, inizio, fine, passo=1):
        self.inizio = inizio
        self.fine = fine
        self.passo = passo

    def __iter__(self):
        corrente = self.inizio
        while corrente < self.fine:
            yield corrente
            corrente += self.passo
```
