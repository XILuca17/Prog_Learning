---
title: "Lettere e posizioni"
type: code
xp: 25
---

# Spiegazione
Una stringa è una sequenza di caratteri. Ogni carattere ha una **posizione** (indice) che parte da **0**:

```python
parola = "pixel"
parola[0]     # 'p'
parola[-1]    # 'l' (l'ultimo)
len(parola)   # 5
```

# Esempio
```python
nome = "Ada"
print(nome[1], len(nome))
```

# Esercizio
Definisci `iniziale_e_finale(parola)` che restituisce una stringa con la **prima** e l'**ultima** lettera (es. `"drago"` → `"do"`).

# Codice
```python
# scrivi qui
```

# Test
```python
eq("drago", iniziale_e_finale("drago"), "do")
eq("re", iniziale_e_finale("re"), "re")
```

# Suggerimenti
1. `parola[0]` e `parola[-1]`.
2. Le stringhe si uniscono con `+`.

# Soluzione
```python
def iniziale_e_finale(parola):
    return parola[0] + parola[-1]
```
