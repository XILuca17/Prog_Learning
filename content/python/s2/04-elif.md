---
title: "Più casi: elif"
type: code
xp: 25
---

# Spiegazione
`elif` ("altrimenti se") aggiunge altri casi. Si controllano **in ordine**: vince il primo vero.

```python
if voto >= 9:
    giudizio = "ottimo"
elif voto >= 6:
    giudizio = "sufficiente"
else:
    giudizio = "insufficiente"
```

# Esempio
```python
temp = 18
if temp > 25:
    print("caldo")
elif temp > 15:
    print("mite")
else:
    print("freddo")
```

# Esercizio
Completa `rango(punti)`: `"oro"` se i punti sono almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```python
def rango(punti):
    # scrivi qui
    pass
```

# Test
```python
eq("95", rango(95), "oro")
eq("70", rango(70), "argento")
eq("55", rango(55), "bronzo")
eq("10", rango(10), "nessuno")
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. Usa `if`, due `elif` e un `else`.

# Soluzione
```python
def rango(punti):
    if punti >= 90:
        return "oro"
    elif punti >= 70:
        return "argento"
    elif punti >= 50:
        return "bronzo"
    else:
        return "nessuno"
```
