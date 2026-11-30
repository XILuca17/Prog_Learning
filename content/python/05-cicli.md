---
title: Giri e rigiri
type: order
topic: cicli
xp: 25
---

# Spiegazione
Un **ciclo** ripete delle istruzioni. Il ciclo `for` scorre gli elementi di una sequenza:

```python
for i in range(3):
    print(i)      # 0, 1, 2
```

`range(a, b)` va da `a` fino a `b` **escluso**. Il ciclo `while` invece ripete finché una condizione è vera.

Spesso si usa un **accumulatore**: una variabile che parte da 0 e a ogni giro aggiunge qualcosa.

# Esempio
```python
totale = 0
for n in range(1, 4):
    totale = totale + n
print(totale)   # 1 + 2 + 3 = 6
```

# Esercizio
Riordina le righe per creare la funzione `somma_pari(n)`, che restituisce la somma di tutti i numeri **pari** da 1 a `n` compreso. Per esempio `somma_pari(6)` = 2 + 4 + 6 = 12.

Il rientro di ogni riga è già giusto: guardalo per capire dove va!

# Codice
```python
def somma_pari(n):
    totale = 0
    for x in range(1, n + 1):
        if x % 2 == 0:
            totale = totale + x
    return totale
```

# Test
```python
eq("somma_pari(6) = 12", somma_pari(6), 12)
eq("somma_pari(1) = 0", somma_pari(1), 0)
eq("somma_pari(10) = 30", somma_pari(10), 30)
eq("somma_pari(7) = 12", somma_pari(7), 12)
```

# Suggerimenti
1. La prima riga è sempre la definizione della funzione con `def`.
2. L'accumulatore `totale` va creato **prima** del ciclo, e il `return` va **dopo** il ciclo (stesso rientro di `for`).
3. Dentro il ciclo prima controlli se `x` è pari, poi lo aggiungi.

# Soluzione
```python
def somma_pari(n):
    totale = 0
    for x in range(1, n + 1):
        if x % 2 == 0:
            totale = totale + x
    return totale
```
