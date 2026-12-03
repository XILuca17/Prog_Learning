---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per funzioni. Scrivile una sotto l'altra.

# Esempio
```python
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```python
# scrivi qui
```

# Fase 1
Scrivi `celsius_a_fahrenheit(c)` (F = C × 9 / 5 + 32).

# Test 1
```python
eq("0 gradi", celsius_a_fahrenheit(0), 32)
eq("100 gradi", celsius_a_fahrenheit(100), 212)
```

# Suggerimenti 1
1. `return c * 9 / 5 + 32`
2. È una sola riga.

# Fase 2
Scrivi `descrivi(c, unita="C")`: restituisce `"20 C"` oppure, con `unita="F"`, la temperatura convertita: `"68.0 F"`.

# Test 2
```python
eq("celsius", descrivi(20), "20 C")
eq("fahrenheit", descrivi(20, "F"), "68.0 F")
```

# Suggerimenti 2
1. Valore predefinito `unita="C"`.
2. Se `unita == "F"` usa `celsius_a_fahrenheit(c)`.

# Fase 3
Scrivi `escursione(temperature)`: restituisce **due valori**, la temperatura minima e la massima della lista.

# Test 3
```python
eq("estremi", escursione([12, 30, 18]), (12, 30))
```

# Suggerimenti 3
1. `return min(temperature), max(temperature)`
2. Due valori separati da virgola.

# Suggerimenti
1. `return c * 9 / 5 + 32`
2. È una sola riga.

# Soluzione
```python
def celsius_a_fahrenheit(c):
    return c * 9 / 5 + 32


def descrivi(c, unita="C"):
    if unita == "F":
        return f"{celsius_a_fahrenheit(c)} F"
    return f"{c} C"


def escursione(temperature):
    return min(temperature), max(temperature)
```
