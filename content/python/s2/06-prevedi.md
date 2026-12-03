---
title: "Leggere le condizioni"
type: predict
xp: 20
---

# Spiegazione
Leggere il codice "a mano" è un'abilità fondamentale: segui le condizioni dall'alto verso il basso e ricorda che con `if/elif/else` viene eseguito **un solo** ramo.

# Esempio
```python
x = 3
if x > 2:
    print("grande")
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```python
livello = 8
oro = 40
if livello > 10:
    print("veterano")
elif livello > 5 and oro > 50:
    print("ricco")
elif livello > 5:
    print("esperto")
else:
    print("novizio")
if not oro > 100:
    print("risparmia")
```

# Suggerimenti
1. Il primo `if` è falso; nel secondo ramo serve anche `oro > 50`.
2. Il secondo `if` è indipendente dal primo blocco.

# Soluzione
```
esperto
risparmia
```
