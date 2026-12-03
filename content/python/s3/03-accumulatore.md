---
title: "Sommare in un ciclo"
type: code
xp: 25
---

# Spiegazione
Per calcolare un totale si usa un **accumulatore**: una variabile che parte da 0 e cresce a ogni giro.

```python
totale = 0
for n in range(1, 4):
    totale += n
print(totale)   # 6
```

# Esempio
```python
prodotto = 1
for n in range(1, 5):
    prodotto *= n
print(prodotto)  # 24
```

# Esercizio
Completa `somma_fino(n)`: restituisce la somma dei numeri da 1 a n (compreso), usando un ciclo.

# Codice
```python
def somma_fino(n):
    # scrivi qui
    pass
```

# Test
```python
eq("fino a 4", somma_fino(4), 10)
eq("fino a 100", somma_fino(100), 5050)
eq("fino a 0", somma_fino(0), 0)
```

# Suggerimenti
1. Parti da `totale = 0`.
2. Il ciclo è `for i in range(1, n + 1)`, poi `return totale` fuori dal ciclo.

# Soluzione
```python
def somma_fino(n):
    totale = 0
    for i in range(1, n + 1):
        totale += i
    return totale
```
