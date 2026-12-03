---
title: "Un ciclo dentro l'altro"
type: code
xp: 25
---

# Spiegazione
Un ciclo può contenerne un altro: per **ogni** giro di quello esterno, quello interno fa **tutti** i suoi giri.

```python
for riga in range(2):
    for colonna in range(3):
        print(riga, colonna)
```

Stampa 2 × 3 = 6 coppie.

# Esempio
```python
for i in range(1, 4):
    print("*" * i)
```

# Esercizio
Completa `tabellina(n)`: restituisce una lista con i prodotti `i * j` per `i` e `j` da 1 a n (prima tutti quelli con i = 1, poi i = 2, …). Per aggiungere a una lista: `lista.append(valore)`.

# Codice
```python
def tabellina(n):
    # scrivi qui
    pass
```

# Test
```python
eq("n = 2", tabellina(2), [1, 2, 2, 4])
eq("n = 3 (lunghezza)", len(tabellina(3)), 9)
eq("ultimo", tabellina(3)[-1], 9)
```

# Suggerimenti
1. Parti da `risultati = []`.
2. Due `for` annidati, poi `risultati.append(i * j)`.

# Soluzione
```python
def tabellina(n):
    risultati = []
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            risultati.append(i * j)
    return risultati
```
