---
title: "Prevedere gli errori: try/except"
type: code
xp: 25
---

# Spiegazione
Se un'operazione può fallire, mettila in un `try`: se succede un errore, Python salta all'`except` invece di fermarsi.

```python
try:
    n = int("ciao")
except ValueError:
    n = 0
```

# Esempio
```python
try:
    print(10 / 0)
except ZeroDivisionError:
    print("impossibile")
```

# Esercizio
Definisci `numero_o_zero(testo)`: converte il testo in intero con `int(...)`; se non è un numero valido restituisce 0.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("valido", numero_o_zero("42"), 42)
eq("non valido", numero_o_zero("abc"), 0)
```

# Suggerimenti
1. `int("abc")` lancia `ValueError`.
2. `try: return int(testo)` / `except ValueError: return 0`

# Soluzione
```python
def numero_o_zero(testo):
    try:
        return int(testo)
    except ValueError:
        return 0
```
