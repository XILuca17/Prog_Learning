---
title: "Sostituire: replace"
type: code
xp: 25
---

# Spiegazione
`testo.replace(vecchio, nuovo)` restituisce una copia con le sostituzioni:

```python
"ciao ciao".replace("ciao", "hey")   # 'hey hey'
```

# Esempio
```python
print("1.000.000".replace(".", ""))
```

# Esercizio
Definisci `censura(frase, parola)`: sostituisce ogni occorrenza della parola con tanti `*` quante sono le sue lettere.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***")
eq("niente", censura("tutto ok", "bug"), "tutto ok")
```

# Suggerimenti
1. `"*" * len(parola)` crea gli asterischi.
2. `frase.replace(parola, …)`

# Soluzione
```python
def censura(frase, parola):
    return frase.replace(parola, "*" * len(parola))
```
