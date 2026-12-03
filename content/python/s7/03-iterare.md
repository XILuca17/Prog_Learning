---
title: "Scorrere un dizionario"
type: code
xp: 25
---

# Spiegazione
Si può scorrere un dizionario in tre modi:

```python
for chiave in voti: ...               # solo le chiavi
for valore in voti.values(): ...      # solo i valori
for nome, voto in voti.items(): ...   # coppie chiave, valore
```

# Esempio
```python
voti = {"Ada": 9, "Bob": 6}
for nome, voto in voti.items():
    print(nome, voto)
```

# Esercizio
Definisci `promossi(voti)`: la lista (in ordine alfabetico) dei nomi con voto **almeno 6**.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("promossi", promossi({"Zoe": 7, "Bob": 5, "Ada": 6}), ["Ada", "Zoe"])
```

# Suggerimenti
1. Scorri `voti.items()`.
2. Raccogli i nomi con voto ≥ 6 e ordina con `sorted`.

# Soluzione
```python
def promossi(voti):
    return sorted(nome for nome, v in voti.items() if v >= 6)
```
