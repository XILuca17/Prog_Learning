---
title: "Contare con un dizionario"
type: code
xp: 25
---

# Spiegazione
Un uso classico: **contare** quante volte compare ogni elemento.

```python
conteggi = {}
for parola in parole:
    conteggi[parola] = conteggi.get(parola, 0) + 1
```

# Esempio
```python
c = {}
for l in "mamma":
    c[l] = c.get(l, 0) + 1
print(c)
```

# Esercizio
Definisci `conta_parole(frase)`: un dizionario con quante volte compare ogni parola (in minuscolo).

# Codice
```python
# scrivi qui
```

# Test
```python
eq("conteggi", conta_parole("Il gatto e il topo"), {"il": 2, "gatto": 1, "e": 1, "topo": 1})
```

# Suggerimenti
1. Parti da `conteggi = {}`.
2. `conteggi[p] = conteggi.get(p, 0) + 1`

# Soluzione
```python
def conta_parole(frase):
    conteggi = {}
    for p in frase.lower().split():
        conteggi[p] = conteggi.get(p, 0) + 1
    return conteggi
```
