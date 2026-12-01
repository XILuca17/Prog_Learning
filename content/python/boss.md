---
title: "Boss: la bottega del drago"
type: boss
topic: progetto
xp: 100
---

# Spiegazione
Il drago Byte ha aperto una bottega e ti ha assunto come programmatore! Per sconfiggere questo boss dovrai mettere insieme tutto quello che hai imparato: **variabili, condizioni, cicli, funzioni, liste e dizionari**.

Il magazzino è un dizionario `nome → (prezzo, quantità)`. Un carrello è una lista di nomi di oggetti (lo stesso oggetto può comparire più volte).

# Esempio
```python
magazzino = {"spada": (30, 2), "pozione": (5, 10)}
prezzo, quantita = magazzino["spada"]
print(prezzo, quantita)   # 30 2
```

# Esercizio
Scrivi tre funzioni:

1. `totale(carrello, magazzino)` → la somma dei prezzi degli oggetti nel carrello.
2. `disponibile(carrello, magazzino)` → `True` se per ogni oggetto ci sono abbastanza pezzi in magazzino (e l'oggetto esiste), altrimenti `False`.
3. `scontrino(carrello, magazzino)` → una stringa con il totale e, se il totale supera 50, uno sconto del 10%:
   - `"Totale: 40"` se il totale è 40
   - `"Totale: 60 - sconto 6 = 54"` se il totale è 60 (usa numeri interi: lo sconto è `totale // 10`)

# Codice
```python
def totale(carrello, magazzino):
    pass


def disponibile(carrello, magazzino):
    pass


def scontrino(carrello, magazzino):
    pass
```

# Fase 1
Scrivi `totale(carrello, magazzino)`: la somma dei prezzi degli oggetti nel carrello.

# Test 1
```python
m = {"spada": (30, 2), "pozione": (5, 10), "mappa": (12, 1)}
eq("totale vuoto", totale([], m), 0)
eq("totale spada+pozione", totale(["spada", "pozione"], m), 35)
eq("totale con ripetizioni", totale(["pozione", "pozione", "mappa"], m), 22)
```

# Fase 2
Scrivi `disponibile(carrello, magazzino)`: `True` solo se ogni oggetto esiste e ce ne sono abbastanza pezzi.

# Test 2
```python
m = {"spada": (30, 2), "pozione": (5, 10), "mappa": (12, 1)}
eq("disponibile ok", disponibile(["spada", "spada"], m), True)
eq("troppe spade", disponibile(["spada", "spada", "spada"], m), False)
eq("oggetto inesistente", disponibile(["drago"], m), False)
```

# Fase 3
Scrivi `scontrino(carrello, magazzino)` con lo sconto del 10% sopra i 50.

# Test 3
```python
m = {"spada": (30, 2), "pozione": (5, 10), "mappa": (12, 1)}
eq("scontrino senza sconto", scontrino(["spada", "pozione"], m), "Totale: 35")
eq("scontrino con sconto", scontrino(["spada", "spada"], m), "Totale: 60 - sconto 6 = 54")
eq("esattamente 50: niente sconto", scontrino(["pozione"] * 10, m), "Totale: 50")
```

# Suggerimenti
1. In `totale`, scorri il carrello e per ogni oggetto prendi `magazzino[oggetto][0]` (il prezzo).
2. In `disponibile` conta quante volte compare ogni oggetto (`carrello.count(oggetto)`) e confrontalo con la quantità; controlla anche `oggetto in magazzino`.
3. In `scontrino` calcola prima il totale chiamando `totale(...)`, poi usa un `if totale > 50` e le f-string.

# Soluzione
```python
def totale(carrello, magazzino):
    somma = 0
    for oggetto in carrello:
        somma += magazzino[oggetto][0]
    return somma


def disponibile(carrello, magazzino):
    for oggetto in carrello:
        if oggetto not in magazzino:
            return False
        if carrello.count(oggetto) > magazzino[oggetto][1]:
            return False
    return True


def scontrino(carrello, magazzino):
    t = totale(carrello, magazzino)
    if t > 50:
        sconto = t // 10
        return f"Totale: {t} - sconto {sconto} = {t - sconto}"
    return f"Totale: {t}"
```
