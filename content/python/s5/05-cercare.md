---
title: "Cercare e contare"
type: code
xp: 25
---

# Spiegazione
- `"ago" in testo` → `True` se il testo contiene "ago"
- `testo.count("a")` → quante volte compare
- `testo.find("ago")` → la posizione, o `-1` se non c'è
- `testo.startswith("Ciao")`, `testo.endswith("!")`

# Esempio
```python
frase = "banana"
print("nan" in frase, frase.count("a"), frase.find("n"))
```

# Esercizio
Definisci `vocali(testo)` che restituisce quante vocali (a, e, i, o, u, minuscole o maiuscole) contiene il testo.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("Pixel", vocali("Pixel"), 2)
eq("AEIOU", vocali("AEIOU"), 5)
eq("nessuna", vocali("brr"), 0)
```

# Suggerimenti
1. Puoi scorrere i caratteri con `for c in testo:`.
2. `c in "aeiou"` controlla se è una vocale (dopo `lower()`).

# Soluzione
```python
def vocali(testo):
    n = 0
    for c in testo.lower():
        if c in "aeiou":
            n += 1
    return n
```
