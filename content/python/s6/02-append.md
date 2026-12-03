---
title: "Aggiungere e togliere"
type: code
xp: 25
---

# Spiegazione
- `lista.append(x)` aggiunge in fondo
- `lista.insert(0, x)` aggiunge in una posizione
- `lista.remove(x)` toglie il primo `x`
- `lista.pop()` toglie (e restituisce) l'ultimo

# Esempio
```python
z = ["spada"]
z.append("scudo")
z.remove("spada")
print(z)
```

# Esercizio
Definisci `aggiorna_zaino(zaino, nuovo, vecchio)`: aggiunge `nuovo` in fondo, toglie `vecchio` e restituisce la lista.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("zaino", aggiorna_zaino(["corda", "torcia"], "mappa", "corda"), ["torcia", "mappa"])
```

# Suggerimenti
1. Prima `zaino.append(nuovo)`.
2. Poi `zaino.remove(vecchio)` e `return zaino`.

# Soluzione
```python
def aggiorna_zaino(zaino, nuovo, vecchio):
    zaino.append(nuovo)
    zaino.remove(vecchio)
    return zaino
```
