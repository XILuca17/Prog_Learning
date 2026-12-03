---
title: "Definire una funzione"
type: code
xp: 25
---

# Spiegazione
Una **funzione** è un pezzo di codice con un nome, da usare quando serve. Si definisce con `def` e si **chiama** con le parentesi:

```python
def saluta():
    print("Ciao!")

saluta()   # stampa Ciao!
saluta()   # di nuovo
```

# Esempio
```python
def urla():
    print("AAAH!")

urla()
```

# Esercizio
Definisci la funzione `fanfara()` che stampa `Ta-da!`, poi **chiamala due volte**.

# Codice
```python
# scrivi qui
```

# Test
```python
check("fanfara definita", callable(globals().get("fanfara")))
check("stampata due volte", OUTPUT.count("Ta-da!") == 2, "Ta-da! deve comparire 2 volte")
```

# Suggerimenti
1. `def fanfara():` e nel blocco rientrato il `print`.
2. Poi, senza rientro, scrivi `fanfara()` due volte.

# Soluzione
```python
def fanfara():
    print("Ta-da!")


fanfara()
fanfara()
```
