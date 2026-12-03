---
title: "Creare una lista"
type: code
xp: 25
---

# Spiegazione
Una **lista** contiene più valori in ordine, tra parentesi quadre:

```python
zaino = ["spada", "pozione", "mappa"]
zaino[0]      # 'spada'
zaino[-1]     # 'mappa'
len(zaino)    # 3
```

# Esempio
```python
numeri = [4, 8, 15]
print(numeri[1], len(numeri))
```

# Esercizio
Crea la lista `pianeti` con `"Mercurio"`, `"Venere"` e `"Terra"`, poi la variabile `ultimo` con l'ultimo elemento (usando l'indice, non scrivendo il nome).

# Codice
```python
# scrivi qui
```

# Test
```python
eq("pianeti", pianeti, ["Mercurio", "Venere", "Terra"])
eq("ultimo", ultimo, "Terra")
```

# Suggerimenti
1. Gli elementi tra `[ ]`, separati da virgole.
2. L'ultimo elemento è `pianeti[-1]`.

# Soluzione
```python
pianeti = ["Mercurio", "Venere", "Terra"]
ultimo = pianeti[-1]
```
