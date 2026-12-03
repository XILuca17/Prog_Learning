---
title: "else e finally"
type: code
xp: 25
---

# Spiegazione
- `else` (dopo gli `except`) si esegue se **non** ci sono stati errori
- `finally` si esegue **sempre**, errore o no (per "pulire")

```python
try:
    n = int(testo)
except ValueError:
    print("non valido")
else:
    print("ok", n)
finally:
    print("fine")
```

# Esempio
```python
try:
    x = 1
except ValueError:
    print("errore")
else:
    print("tutto bene")
finally:
    print("fine")
```

# Esercizio
Definisci `prova(testo, registro)`: prova a convertire `testo` in intero; aggiungi a `registro` (una lista) `"ok"` se riesce o `"errore"` se fallisce, e **in ogni caso** `"fine"`. Restituisci il numero o `None`.

# Codice
```python
# scrivi qui
```

# Test
```python
r = []
eq("valido", prova("5", r), 5)
eq("registro ok", r, ["ok", "fine"])
r2 = []
eq("non valido", prova("x", r2), None)
eq("registro errore", r2, ["errore", "fine"])
```

# Suggerimenti
1. `except ValueError` → "errore"; `else` → "ok"; `finally` → "fine".
2. Restituisci il risultato dopo il blocco `try`.

# Soluzione
```python
def prova(testo, registro):
    risultato = None
    try:
        risultato = int(testo)
    except ValueError:
        registro.append("errore")
    else:
        registro.append("ok")
    finally:
        registro.append("fine")
    return risultato
```
