---
title: "Restituire un valore: return"
type: code
xp: 25
---

# Spiegazione
`print` **mostra** un valore; `return` lo **restituisce** a chi ha chiamato la funzione, che può usarlo:

```python
def doppio(n):
    return n * 2

x = doppio(5) + 1   # 11
```

Appena si esegue `return`, la funzione termina.

# Esempio
```python
def area(base, altezza):
    return base * altezza

print(area(3, 4))
```

# Esercizio
Definisci `media(a, b)` che **restituisce** la media dei due numeri.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("4 e 6", media(4, 6), 5)
eq("1 e 2", media(1, 2), 1.5)
```

# Suggerimenti
1. Somma e dividi per 2, attenzione alle parentesi.
2. `return (a + b) / 2`

# Soluzione
```python
def media(a, b):
    return (a + b) / 2
```
