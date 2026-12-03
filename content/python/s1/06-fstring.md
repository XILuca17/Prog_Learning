---
title: "Mettere valori nel testo: f-string"
type: code
xp: 25
---

# Spiegazione
Per mettere una variabile dentro un testo si usa la **f-string**: una `f` prima delle virgolette e la variabile tra **graffe**:

```python
nome = "Ada"
livello = 7
print(f"{nome} è al livello {livello}")
```

Dentro le graffe puoi anche fare calcoli: `{livello + 1}`.

# Esempio
```python
oro = 30
print(f"Hai {oro} monete, il doppio sarebbe {oro * 2}")
```

# Esercizio
Con `eroe = "Luna"` e `livello = 4`, stampa esattamente `Luna è al livello 4, prossimo: 5` usando una f-string.

# Codice
```python
# scrivi qui
```

# Test
```python
check("frase giusta", OUTPUT.strip() == "Luna è al livello 4, prossimo: 5", "atteso: Luna è al livello 4, prossimo: 5")
```

# Suggerimenti
1. `print(f"... {variabile} ...")`
2. Il livello successivo è `{livello + 1}`.

# Soluzione
```python
eroe = "Luna"
livello = 4
print(f"{eroe} è al livello {livello}, prossimo: {livello + 1}")
```
