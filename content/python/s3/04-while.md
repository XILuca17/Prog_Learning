---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
`while condizione:` ripete il blocco **finché** la condizione è vera. Qualcosa nel blocco deve cambiare, altrimenti il ciclo non finisce mai!

```python
vite = 3
while vite > 0:
    print("Ancora", vite)
    vite -= 1
```

# Esempio
```python
n = 1
while n < 100:
    n *= 2
print(n)  # 128
```

# Esercizio
Completa `anni_per_raddoppio(soldi)`: ogni anno i soldi crescono del 10% (`soldi *= 1.1`). Restituisci quanti anni servono perché diventino **almeno il doppio** di quelli iniziali.

# Codice
```python
def anni_per_raddoppio(soldi):
    # scrivi qui
    pass
```

# Test
```python
eq("da 100", anni_per_raddoppio(100), 8)
eq("da 1", anni_per_raddoppio(1), 8)
```

# Suggerimenti
1. Salva l'obiettivo prima del ciclo: `obiettivo = soldi * 2`.
2. Nel `while` aumenta i soldi e conta gli anni.

# Soluzione
```python
def anni_per_raddoppio(soldi):
    obiettivo = soldi * 2
    anni = 0
    while soldi < obiettivo:
        soldi *= 1.1
        anni += 1
    return anni
```
