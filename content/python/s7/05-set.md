---
title: "Insiemi: set"
type: code
xp: 25
---

# Spiegazione
Un **set** contiene valori **senza doppioni** e senza ordine:

```python
s = set([1, 1, 2])    # {1, 2}
a & b                 # elementi in comune
a | b                 # tutti
a - b                 # in a ma non in b
```

# Esempio
```python
visti = {"Roma", "Milano"}
visti.add("Roma")
print(len(visti))
```

# Esercizio
Definisci `in_comune(a, b)`: la lista **ordinata** degli elementi presenti in entrambe le liste, senza doppioni.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("comuni", in_comune([3, 1, 2, 2], [2, 3, 4]), [2, 3])
eq("nessuno", in_comune([1], [2]), [])
```

# Suggerimenti
1. Trasforma in set: `set(a) & set(b)`.
2. Poi `sorted(...)` restituisce una lista ordinata.

# Soluzione
```python
def in_comune(a, b):
    return sorted(set(a) & set(b))
```
