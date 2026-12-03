---
title: "Tuple: liste che non cambiano"
type: code
xp: 25
---

# Spiegazione
Una **tupla** è come una lista ma **non si può modificare**. Si scrive con le tonde:

```python
punto = (3, 4)
x, y = punto     # spacchettamento
```

Le tuple vanno bene per dati fissi (coordinate, coppie) e possono essere chiavi di dizionario.

# Esempio
```python
colori = {(255, 0, 0): "rosso"}
print(colori[(255, 0, 0)])
```

# Esercizio
Definisci `distanza(p, q)`: la distanza "a scacchiera" tra due punti tupla, cioè `|x1 - x2| + |y1 - y2|` (`abs` dà il valore assoluto).

# Codice
```python
# scrivi qui
```

# Test
```python
eq("distanza", distanza((1, 2), (4, 6)), 7)
eq("stesso punto", distanza((0, 0), (0, 0)), 0)
```

# Suggerimenti
1. Spacchetta: `x1, y1 = p`.
2. `abs(x1 - x2) + abs(y1 - y2)`

# Soluzione
```python
def distanza(p, q):
    x1, y1 = p
    x2, y2 = q
    return abs(x1 - x2) + abs(y1 - y2)
```
