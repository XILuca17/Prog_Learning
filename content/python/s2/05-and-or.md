---
title: "Combinare condizioni: and, or, not"
type: code
xp: 25
---

# Spiegazione
- `a and b` è vero se **entrambe** sono vere
- `a or b` è vero se **almeno una** è vera
- `not a` rovescia: vero diventa falso

```python
if oro >= 50 and livello >= 3:
    print("Puoi comprare la spada")
```

# Esempio
```python
pioggia = False
ombrello = True
print(not pioggia or ombrello)  # True
```

# Esercizio
Completa `puo_entrare(eta, biglietto)`: restituisce `True` se l'età è almeno 12 **e** c'è il biglietto (`biglietto` è `True`/`False`), oppure se l'età è almeno 65 (gli anziani entrano gratis).

# Codice
```python
def puo_entrare(eta, biglietto):
    # scrivi qui
    pass
```

# Test
```python
eq("ragazzo con biglietto", puo_entrare(14, True), True)
eq("ragazzo senza", puo_entrare(14, False), False)
eq("bambino", puo_entrare(8, True), False)
eq("anziano senza biglietto", puo_entrare(70, False), True)
```

# Suggerimenti
1. Due casi uniti da `or`; il primo è a sua volta un `and`.
2. `return (eta >= 12 and biglietto) or eta >= 65`

# Soluzione
```python
def puo_entrare(eta, biglietto):
    return (eta >= 12 and biglietto) or eta >= 65
```
