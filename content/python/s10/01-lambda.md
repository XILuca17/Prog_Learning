---
title: "Funzioni lampo e key="
type: code
xp: 25
---

# Spiegazione
Una **lambda** è una funzione senza nome in una riga: `lambda x: x * 2`. Serve soprattutto come `key` per ordinare:

```python
eroi = [("Ada", 9), ("Bob", 7)]
sorted(eroi, key=lambda e: e[1])    # ordina per il secondo elemento
max(parole, key=len)                # la parola più lunga
```

# Esempio
```python
parole = ["kiwi", "banana", "fico"]
print(sorted(parole, key=len))
```

# Esercizio
Definisci `classifica(giocatori)`: riceve coppie `(nome, punti)` e le restituisce ordinate per punti **decrescenti** e, a parità, per nome.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("classifica", classifica([("Bob", 5), ("Ada", 9), ("Cid", 9)]), [("Ada", 9), ("Cid", 9), ("Bob", 5)])
```

# Suggerimenti
1. La `key` può restituire una tupla: si confronta prima il primo elemento.
2. `key=lambda g: (-g[1], g[0])`

# Soluzione
```python
def classifica(giocatori):
    return sorted(giocatori, key=lambda g: (-g[1], g[0]))
```
