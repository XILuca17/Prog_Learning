---
title: Tuple e spacchettamento
type: predict
xp: 25
---

# Spiegazione
Una **tupla** è come una lista ma **immutabile**: una volta creata non si può cambiare. Si scrive con le parentesi tonde:

```python
punto = (3, 4)
colori = ("rosso", "verde", "blu")
```

Lo **spacchettamento** assegna più variabili in una volta sola:

```python
x, y = punto           # x = 3, y = 4
a, b = b, a            # scambio di due variabili, senza variabili temporanee!
primo, *resto = [1, 2, 3, 4]   # primo = 1, resto = [2, 3, 4]
```

Una funzione può restituire più valori: in realtà restituisce una tupla.

# Esempio
```python
def min_max(numeri):
    return min(numeri), max(numeri)

basso, alto = min_max([4, 9, 1])
print(basso, alto)   # 1 9
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```python
a, b = 5, 8
a, b = b, a + b
print(a, b)
primo, *mezzo, ultimo = [10, 20, 30, 40, 50]
print(primo, ultimo)
print(mezzo)
coppia = ("Ada", 36)
nome, eta = coppia
print(f"{nome}:{eta * 2}")
print(len((1, 2, 3)) + len(()))
```

# Suggerimenti
1. Nella seconda riga i valori a destra vengono calcolati **prima** di assegnarli: `b, a + b` usa i valori vecchi (8 e 13).
2. Con `*mezzo` la variabile raccoglie tutto quello che sta tra il primo e l'ultimo, in una lista.
3. `()` è la tupla vuota: lunghezza 0.

# Soluzione
```
8 13
10 50
[20, 30, 40]
Ada:72
3
```
