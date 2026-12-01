---
title: Proprietà e incapsulamento
type: bug
xp: 30
---

# Spiegazione
Per convenzione un attributo che inizia con `_` è "privato": non andrebbe toccato da fuori.

Con `@property` crei attributi **calcolati** o **controllati**: si leggono come un attributo, ma eseguono un metodo.

```python
class Temperatura:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def fahrenheit(self):              # si legge: t.fahrenheit
        return self._celsius * 9 / 5 + 32

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, valore):         # si scrive: t.celsius = 20
        if valore < -273.15:
            raise ValueError("troppo freddo!")
        self._celsius = valore
```

Esistono anche `@staticmethod` (non riceve `self`) e `@classmethod` (riceve la classe come `cls`, utile per costruttori alternativi).

# Esempio
```python
class Punto:
    def __init__(self, x, y):
        self.x, self.y = x, y

    @classmethod
    def origine(cls):
        return cls(0, 0)
```

# Esercizio
La classe `ContoBancario` deve avere un saldo che si legge con `conto.saldo` ma **non si può impostare negativo** (in quel caso solleva `ValueError`), e un costruttore alternativo `ContoBancario.vuoto()`. Correggi i bug.

# Codice
```python
class ContoBancario:
    def __init__(self, saldo):
        self.saldo = saldo

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valore):
        if valore < 0:
            raise ValueError("saldo negativo")
        self.saldo = valore

    @staticmethod
    def vuoto(cls):
        return cls(0)
```

# Test
```python
c = ContoBancario(50)
eq("saldo iniziale", c.saldo, 50)
c.saldo = 80
eq("saldo aggiornato", c.saldo, 80)
try:
    c.saldo = -5
    check("negativo rifiutato", False, "doveva sollevare ValueError")
except ValueError:
    check("negativo rifiutato", True)
eq("saldo invariato", c.saldo, 80)
eq("conto vuoto", ContoBancario.vuoto().saldo, 0)
```

# Suggerimenti
1. Nel setter, `self.saldo = valore` richiama di nuovo il setter all'infinito: il valore va salvato nell'attributo "privato" `self._saldo`.
2. Un metodo che riceve `cls` deve essere un `@classmethod`, non uno `@staticmethod`.

# Soluzione
```python
class ContoBancario:
    def __init__(self, saldo):
        self.saldo = saldo

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valore):
        if valore < 0:
            raise ValueError("saldo negativo")
        self._saldo = valore

    @classmethod
    def vuoto(cls):
        return cls(0)
```
