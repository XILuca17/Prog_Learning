---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi supera le sue regole. Scrivi le tre funzioni una sotto l'altra.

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
Scrivi `pedaggio(eta)`: 0 monete sotto i 10 anni, 5 dai 10 ai 64 anni, 2 dai 65 in su.

# Test 1
```python
eq("bambino", pedaggio(6), 0)
eq("adulto", pedaggio(30), 5)
eq("10 anni", pedaggio(10), 5)
eq("anziano", pedaggio(70), 2)
```

# Suggerimenti 1
1. `if eta < 10: return 0`
2. Poi `elif eta < 65: return 5` ed `else: return 2`.

# Fase 2
Scrivi `puo_passare(eta, monete)`: vero se le monete bastano a pagare il pedaggio (usa la funzione `pedaggio`).

# Test 2
```python
eq("bastano", puo_passare(30, 5), True)
eq("non bastano", puo_passare(30, 4), False)
eq("gratis", puo_passare(5, 0), True)
```

# Suggerimenti 2
1. Confronta `monete >= pedaggio(eta)`.
2. `return monete >= pedaggio(eta)`

# Fase 3
Scrivi `messaggio(eta, monete)`: `"Passa pure"` se può passare, `"Ti mancano N monete"` altrimenti (con N calcolato).

# Test 3
```python
eq("passa", messaggio(30, 9), "Passa pure")
eq("mancano", messaggio(30, 2), "Ti mancano 3 monete")
```

# Suggerimenti 3
1. Usa `if puo_passare(...)`.
2. `return f"Ti mancano {pedaggio(eta) - monete} monete"`

# Suggerimenti
1. `if eta < 10: return 0`
2. Poi `elif eta < 65: return 5` ed `else: return 2`.

# Soluzione
```python
def pedaggio(eta):
    if eta < 10:
        return 0
    elif eta < 65:
        return 5
    else:
        return 2


def puo_passare(eta, monete):
    return monete >= pedaggio(eta)


def messaggio(eta, monete):
    if puo_passare(eta, monete):
        return "Passa pure"
    return f"Ti mancano {pedaggio(eta) - monete} monete"
```
