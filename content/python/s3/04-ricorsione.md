---
title: Ricorsione
type: bug
xp: 30
---

# Spiegazione
Una funzione **ricorsiva** chiama sé stessa su un problema più piccolo. Servono sempre due parti:

1. il **caso base**, che si risolve subito e ferma la ricorsione
2. il **passo ricorsivo**, che riduce il problema

```python
def fattoriale(n):
    if n <= 1:          # caso base
        return 1
    return n * fattoriale(n - 1)   # passo ricorsivo
```

Senza caso base la ricorsione non finisce mai e Python solleva `RecursionError`.

La ricorsione è naturale per le strutture annidate, come liste dentro liste.

# Esempio
```python
def conta_giu(n):
    if n == 0:
        return ["via!"]
    return [n] + conta_giu(n - 1)

print(conta_giu(3))   # [3, 2, 1, 'via!']
```

# Esercizio
Correggi le due funzioni ricorsive:

- `somma_cifre(n)` → la somma delle cifre di un intero non negativo (es. 1234 → 10)
- `appiattisci(lista)` → trasforma liste annidate in una lista "piatta" (es. `[1, [2, [3]], 4]` → `[1, 2, 3, 4]`)

# Codice
```python
def somma_cifre(n):
    if n < 10:
        return 0
    return n % 10 + somma_cifre(n // 10)


def appiattisci(lista):
    risultato = []
    for x in lista:
        if isinstance(x, list):
            risultato.append(appiattisci(x))
        else:
            risultato.append(x)
    return risultato
```

# Test
```python
eq("somma cifre 1234", somma_cifre(1234), 10)
eq("una cifra", somma_cifre(7), 7)
eq("zero", somma_cifre(0), 0)
eq("appiattisci", appiattisci([1, [2, [3]], 4]), [1, 2, 3, 4])
eq("liste vuote", appiattisci([[], [[]], 5]), [5])
```

# Suggerimenti
1. Con un numero di una sola cifra, la somma delle cifre è il numero stesso: cosa deve restituire il caso base?
2. `append` aggiunge la lista appiattita come **un unico** elemento. Per aggiungere i suoi elementi uno per uno serve `extend`.

# Soluzione
```python
def somma_cifre(n):
    if n < 10:
        return n
    return n % 10 + somma_cifre(n // 10)


def appiattisci(lista):
    risultato = []
    for x in lista:
        if isinstance(x, list):
            risultato.extend(appiattisci(x))
        else:
            risultato.append(x)
    return risultato
```
