---
title: "Boss: il quartiermastro delle liste"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro gestisce l'inventario della nave. Tre funzioni sulle liste.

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
Scrivi `aggiungi_unico(lista, oggetto)`: aggiunge l'oggetto solo se non c'è già e restituisce la lista.

# Test 1
```python
eq("aggiunto", aggiungi_unico(["a"], "b"), ["a", "b"])
eq("doppione", aggiungi_unico(["a"], "a"), ["a"])
```

# Suggerimenti 1
1. `if oggetto not in lista:`
2. Poi `lista.append(oggetto)` e `return lista`.

# Fase 2
Scrivi `sopra_media(numeri)`: i numeri maggiori della media, nell'ordine originale.

# Test 2
```python
eq("sopra", sopra_media([1, 5, 9, 3]), [5, 9])
```

# Suggerimenti 2
1. Calcola prima la media.
2. Una comprehension con `if n > media`.

# Fase 3
Scrivi `trasponi(griglia)`: scambia righe e colonne (`[[1, 2], [3, 4]]` → `[[1, 3], [2, 4]]`).

# Test 3
```python
eq("2x2", trasponi([[1, 2], [3, 4]]), [[1, 3], [2, 4]])
eq("2x3", trasponi([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])
```

# Suggerimenti 3
1. La colonna `c` è `[riga[c] for riga in griglia]`.
2. `[[riga[c] for riga in griglia] for c in range(len(griglia[0]))]`

# Suggerimenti
1. `if oggetto not in lista:`
2. Poi `lista.append(oggetto)` e `return lista`.

# Soluzione
```python
def aggiungi_unico(lista, oggetto):
    if oggetto not in lista:
        lista.append(oggetto)
    return lista


def sopra_media(numeri):
    media = sum(numeri) / len(numeri)
    return [n for n in numeri if n > media]


def trasponi(griglia):
    return [[riga[c] for riga in griglia] for c in range(len(griglia[0]))]
```
