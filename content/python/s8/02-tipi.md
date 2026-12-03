---
title: "Errori diversi, risposte diverse"
type: code
xp: 25
---

# Spiegazione
Ogni errore ha un **tipo**. Si possono gestire in modo diverso con più `except`:

```python
try:
    risultato = lista[i] / divisore
except IndexError:
    ...
except ZeroDivisionError:
    ...
```

Tipi comuni: `ValueError`, `TypeError`, `KeyError`, `IndexError`, `ZeroDivisionError`.

# Esempio
```python
try:
    {}["x"]
except KeyError:
    print("chiave mancante")
```

# Esercizio
Definisci `dividi(lista, i, d)`: restituisce `lista[i] / d`; se l'indice non esiste restituisce `"indice"`, se `d` è 0 restituisce `"zero"`.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("ok", dividi([10, 20], 1, 4), 5)
eq("indice", dividi([10], 5, 1), "indice")
eq("zero", dividi([10], 0, 0), "zero")
```

# Suggerimenti
1. Due `except`: `IndexError` e `ZeroDivisionError`.
2. Nel `try` c'è solo `return lista[i] / d`.

# Soluzione
```python
def dividi(lista, i, d):
    try:
        return lista[i] / d
    except IndexError:
        return "indice"
    except ZeroDivisionError:
        return "zero"
```
