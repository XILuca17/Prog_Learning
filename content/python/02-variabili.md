---
title: Variabili e conti
type: predict
topic: variabili
xp: 20
---

# Spiegazione
Una **variabile** è una scatola con un nome in cui metti un valore. Si crea con `=`:

```python
vite = 3
nome = "Pixel"
```

Python fa i conti come una calcolatrice: `+`, `-`, `*` (per), `/` (diviso, dà sempre un numero con la virgola), `//` (divisione intera) e `%` (il resto).

Una variabile può cambiare valore: `vite = vite - 1` prende il valore attuale, toglie 1 e lo rimette nella scatola.

# Esempio
```python
monete = 10
monete = monete + 5
print(monete)      # 15
print(7 // 2, 7 % 2)  # 3 1
```

# Esercizio
Leggi con attenzione il programma qui sotto e scrivi **esattamente** cosa stampa, riga per riga. Poi premi **Verifica**: il programma verrà eseguito davvero e confronteremo il risultato con la tua previsione.

# Codice
```python
punti = 4
punti = punti * 3
bonus = punti // 5
print(punti)
print(bonus)
print(punti % 5 + bonus)
```

# Suggerimenti
1. Procedi una riga alla volta: dopo la seconda riga `punti` vale 4 × 3.
2. `//` è la divisione intera (scarta i decimali) e `%` è il resto della divisione.
3. 12 // 5 fa 2, e 12 % 5 fa 2.

# Soluzione
```
12
2
4
```
