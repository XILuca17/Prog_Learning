---
title: "Chiavi che mancano: in e get"
type: code
xp: 25
---

# Spiegazione
Leggere una chiave che non esiste dà errore (`KeyError`). Due soluzioni:

```python
"oro" in eroe            # True/False: la chiave c'è?
eroe.get("oro", 0)       # il valore, o 0 se manca
```

# Esempio
```python
prezzi = {"spada": 50}
print(prezzi.get("arco", "non disponibile"))
```

# Esercizio
Definisci `prezzo(listino, oggetto)`: restituisce il prezzo dal dizionario `listino`, oppure `-1` se l'oggetto non c'è.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("presente", prezzo({"spada": 50}, "spada"), 50)
eq("assente", prezzo({"spada": 50}, "arco"), -1)
```

# Suggerimenti
1. `listino.get(oggetto, -1)`
2. Senza `get`: `if oggetto in listino:`.

# Soluzione
```python
def prezzo(listino, oggetto):
    return listino.get(oggetto, -1)
```
