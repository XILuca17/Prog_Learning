---
title: "Uscire o saltare: break e continue"
type: code
xp: 25
---

# Spiegazione
- `break` **esce** subito dal ciclo
- `continue` **salta** al giro successivo

```python
for n in range(10):
    if n == 5:
        break        # si ferma a 5
    if n % 2 == 0:
        continue     # salta i pari
    print(n)         # 1 3
```

# Esempio
```python
for n in range(1, 100):
    if n * n > 50:
        print(n)
        break
```

# Esercizio
Completa `primo_multiplo(numeri, k)`: restituisce il primo numero della lista che è multiplo di `k`, oppure `None` se non c'è. Usa un ciclo e fermati appena lo trovi.

# Codice
```python
def primo_multiplo(numeri, k):
    # scrivi qui
    pass
```

# Test
```python
eq("multiplo di 7", primo_multiplo([3, 14, 21], 7), 14)
eq("nessuno", primo_multiplo([1, 2, 4], 3), None)
```

# Suggerimenti
1. Puoi anche fare `return n` direttamente dentro il ciclo.
2. Dopo il ciclo restituisci `None`.

# Soluzione
```python
def primo_multiplo(numeri, k):
    trovato = None
    for n in numeri:
        if n % k == 0:
            trovato = n
            break
    return trovato
```
