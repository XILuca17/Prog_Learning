---
title: "Vero o falso"
type: code
xp: 25
---

# Spiegazione
Un **confronto** produce `True` (vero) o `False` (falso):

| | |
|---|---|
| `==` uguale | `!=` diverso |
| `<` `>` | minore, maggiore |
| `<=` `>=` | minore o uguale, maggiore o uguale |

Attenzione: `=` assegna, `==` confronta!

# Esempio
```python
print(5 > 3)    # True
print(2 == 3)   # False
```

# Esercizio
Con `vite = 0`, crea la variabile `sconfitto` che vale `True` se le vite sono uguali a 0 (usa un confronto, non scrivere True a mano).

# Codice
```python
# scrivi qui
```

# Test
```python
eq("sconfitto", sconfitto, True)
vite = 2
eq("confronto (prova)", vite == 0, False)
```

# Suggerimenti
1. Il confronto di uguaglianza è `==`.
2. `sconfitto = vite == 0`

# Soluzione
```python
vite = 0
sconfitto = vite == 0
```
