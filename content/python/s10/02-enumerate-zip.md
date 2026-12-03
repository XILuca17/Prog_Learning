---
title: "enumerate e zip"
type: code
xp: 25
---

# Spiegazione
- `enumerate(lista)` dà coppie **(indice, elemento)**
- `zip(a, b)` scorre **due liste insieme**

```python
for i, nome in enumerate(["Ada", "Bob"], start=1):
    print(i, nome)           # 1 Ada, 2 Bob
for nome, voto in zip(nomi, voti):
    ...
```

# Esempio
```python
for i, c in enumerate("ok"):
    print(i, c)
```

# Esercizio
Definisci `pagella(nomi, voti)`: restituisce righe come `"1. Ada: 9"` usando `enumerate` (da 1) e `zip`.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("pagella", pagella(["Ada", "Bob"], [9, 7]), ["1. Ada: 9", "2. Bob: 7"])
```

# Suggerimenti
1. `zip(nomi, voti)` dà le coppie; `enumerate(..., start=1)` le numera.
2. `for i, (n, v) in enumerate(zip(nomi, voti), start=1)`

# Soluzione
```python
def pagella(nomi, voti):
    return [f"{i}. {n}: {v}" for i, (n, v) in enumerate(zip(nomi, voti), start=1)]
```
