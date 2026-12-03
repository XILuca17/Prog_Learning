---
title: "Eccezioni personalizzate"
type: code
xp: 25
---

# Spiegazione
Puoi creare i **tuoi** tipi di errore come classi che ereditano da `Exception`:

```python
class PozioneFinita(Exception):
    pass

raise PozioneFinita("borsa vuota")
```

Così chi usa il tuo codice può gestire proprio quell'errore con `except PozioneFinita:`.

# Esempio
```python
class TroppoCaldo(Exception):
    pass

try:
    raise TroppoCaldo("40 gradi")
except TroppoCaldo as e:
    print("errore:", e)
```

# Esercizio
Crea l'eccezione `ManaInsufficiente` e la funzione `lancia(mana, costo)`: restituisce il mana rimasto, oppure lancia `ManaInsufficiente` se il costo supera il mana.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("lancio", lancia(20, 5), 15)
try:
    lancia(3, 10)
    check("lancia l'eccezione", False, "deve lanciare ManaInsufficiente")
except ManaInsufficiente:
    check("lancia l'eccezione", True)
check("è un'eccezione", issubclass(ManaInsufficiente, Exception))
```

# Suggerimenti
1. `class ManaInsufficiente(Exception): pass`
2. Nella funzione: `raise ManaInsufficiente(...)`.

# Soluzione
```python
class ManaInsufficiente(Exception):
    pass


def lancia(mana, costo):
    if costo > mana:
        raise ManaInsufficiente("mana insufficiente")
    return mana - costo
```
