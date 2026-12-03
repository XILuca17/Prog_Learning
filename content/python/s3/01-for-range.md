---
title: "Ripetere N volte: for e range"
type: code
xp: 25
---

# Spiegazione
`for i in range(n):` ripete il blocco **n volte**; `i` vale 0, 1, 2, … fino a `n - 1`:

```python
for i in range(3):
    print("giro", i)   # giro 0, giro 1, giro 2
```

# Esempio
```python
for i in range(4):
    print("*")
```

# Esercizio
Stampa i numeri da 0 a 4, uno per riga, usando `for` e `range`.

# Codice
```python
# scrivi qui
```

# Test
```python
check("da 0 a 4", OUTPUT.split() == ["0", "1", "2", "3", "4"], "attesi i numeri 0 1 2 3 4 uno per riga")
```

# Suggerimenti
1. `range(5)` produce 0, 1, 2, 3, 4.
2. `for i in range(5): print(i)` (su due righe, con il rientro).

# Soluzione
```python
for i in range(5):
    print(i)
```
