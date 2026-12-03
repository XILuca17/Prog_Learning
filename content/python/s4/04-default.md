---
title: "Valori predefiniti"
type: code
xp: 25
---

# Spiegazione
Un parametro può avere un **valore predefinito**: se chi chiama non lo passa, si usa quello.

```python
def saluta(nome, saluto="Ciao"):
    return f"{saluto} {nome}"

saluta("Ada")            # Ciao Ada
saluta("Ada", "Ehi")     # Ehi Ada
```

# Esempio
```python
def potenza(base, esp=2):
    return base ** esp

print(potenza(3), potenza(2, 5))
```

# Esercizio
Definisci `prezzo_finale(prezzo, sconto=0)`: restituisce il prezzo scontato della percentuale `sconto` (es. 20 = 20%).

# Codice
```python
# scrivi qui
```

# Test
```python
eq("senza sconto", prezzo_finale(50), 50)
eq("20%", prezzo_finale(50, 20), 40)
```

# Suggerimenti
1. `sconto=0` nella definizione.
2. `return prezzo * (100 - sconto) / 100`

# Soluzione
```python
def prezzo_finale(prezzo, sconto=0):
    return prezzo * (100 - sconto) / 100
```
