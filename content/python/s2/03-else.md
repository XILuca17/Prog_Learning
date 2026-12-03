---
title: "Altrimenti: else"
type: code
xp: 25
---

# Spiegazione
`else` indica cosa fare quando la condizione è **falsa**:

```python
if eta >= 18:
    print("maggiorenne")
else:
    print("minorenne")
```

Viene eseguito **uno solo** dei due blocchi.

# Esempio
```python
n = 7
if n % 2 == 0:
    print("pari")
else:
    print("dispari")
```

# Esercizio
Scrivi la funzione `parita(n)` che restituisce `"pari"` o `"dispari"`. (Una funzione si scrive con `def` e restituisce con `return`: la vedrai bene più avanti.)

# Codice
```python
def parita(n):
    # scrivi qui
    pass
```

# Test
```python
eq("4", parita(4), "pari")
eq("7", parita(7), "dispari")
eq("0", parita(0), "pari")
```

# Suggerimenti
1. Un numero è pari se il resto della divisione per 2 è 0: `n % 2 == 0`.
2. Nei due blocchi usa `return "pari"` e `return "dispari"`.

# Soluzione
```python
def parita(n):
    if n % 2 == 0:
        return "pari"
    else:
        return "dispari"
```
