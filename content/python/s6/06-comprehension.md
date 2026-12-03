---
title: "Liste in una riga: comprehension"
type: code
xp: 25
---

# Spiegazione
Una **list comprehension** costruisce una lista da un'altra in una riga:

```python
quadrati = [n * n for n in range(5)]           # [0, 1, 4, 9, 16]
pari = [n for n in numeri if n % 2 == 0]       # solo i pari
```

Forma: `[espressione for elemento in sequenza if condizione]`.

# Esempio
```python
parole = ["re", "drago", "elfo"]
print([p.upper() for p in parole if len(p) > 2])
```

# Esercizio
Definisci `lunghezze_lunghe(parole)`: con una comprehension, restituisce le **lunghezze** delle parole con più di 3 lettere.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("lunghezze", lunghezze_lunghe(["re", "drago", "elfo", "ok"]), [5, 4])
```

# Suggerimenti
1. `[len(p) for p in parole if ...]`
2. La condizione è `len(p) > 3`.

# Soluzione
```python
def lunghezze_lunghe(parole):
    return [len(p) for p in parole if len(p) > 3]
```
