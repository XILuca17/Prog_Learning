---
title: Comprehension
type: bug
xp: 30
---

# Spiegazione
Le **comprehension** creano liste, set e dizionari in una riga:

```python
quadrati = [n * n for n in range(5)]              # [0, 1, 4, 9, 16]
pari = [n for n in range(10) if n % 2 == 0]       # con filtro
lunghezze = {p: len(p) for p in ["ape", "orso"]}  # dizionario
iniziali = {p[0] for p in ["ape", "asino", "bue"]} # set: {'a', 'b'}
```

La forma è: `[espressione for elemento in sequenza if condizione]`.

Si possono anche annidare: `[(x, y) for x in range(2) for y in range(2)]`.

# Esempio
```python
voti = {"Ada": 9, "Bob": 5, "Cid": 7}
promossi = [nome for nome, v in voti.items() if v >= 6]
print(promossi)   # ['Ada', 'Cid']
```

# Esercizio
Le tre funzioni usano comprehension ma contengono bug:

- `maiuscole(parole)` → le parole lunghe **almeno 4** lettere, in maiuscolo
- `inverti(d)` → un nuovo dizionario con chiavi e valori scambiati
- `griglia(n)` → la lista delle coppie `(riga, colonna)` per una griglia n×n, riga per riga

# Codice
```python
def maiuscole(parole):
    return [p.upper() for p in parole if len(p) > 4]

def inverti(d):
    return {k: v for k, v in d.items()}

def griglia(n):
    return [(r, c) for c in range(n) for r in range(n)]
```

# Test
```python
eq("maiuscole", maiuscole(["re", "drago", "elfo", "orco"]), ["DRAGO", "ELFO", "ORCO"])
eq("inverti", inverti({"a": 1, "b": 2}), {1: "a", 2: "b"})
eq("griglia 2x2", griglia(2), [(0, 0), (0, 1), (1, 0), (1, 1)])
eq("griglia 0", griglia(0), [])
```

# Suggerimenti
1. "Almeno 4" include il 4: serve `>=`.
2. Per scambiare chiavi e valori la parte prima dei due punti deve essere `v` e quella dopo `k`.
3. Nelle comprehension annidate il **primo** `for` è quello esterno: per andare riga per riga il primo ciclo deve essere su `r`.

# Soluzione
```python
def maiuscole(parole):
    return [p.upper() for p in parole if len(p) >= 4]

def inverti(d):
    return {v: k for k, v in d.items()}

def griglia(n):
    return [(r, c) for r in range(n) for c in range(n)]
```
