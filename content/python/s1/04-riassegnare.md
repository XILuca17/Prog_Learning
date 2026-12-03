---
title: "Cambiare il valore"
type: code
xp: 25
---

# Spiegazione
Una variabile può cambiare valore. A destra dell'`=` puoi usare il suo valore **attuale**:

```python
vite = 3
vite = vite - 1   # ora vale 2
```

Scorciatoie: `vite -= 1`, `punti += 10`, `danno *= 2`.

# Esempio
```python
punti = 10
punti += 5
print(punti)  # 15
```

# Esercizio
Parti da `monete = 20`. Poi **aggiungi 15** monete e infine **raddoppia** il totale, aggiornando sempre la stessa variabile.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("monete finali", monete, 70)
```

# Suggerimenti
1. Prima `monete += 15` (fa 35), poi `monete *= 2`.
2. Alla fine `monete` deve valere 70.

# Soluzione
```python
monete = 20
monete += 15
monete *= 2
```
