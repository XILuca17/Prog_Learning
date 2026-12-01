---
title: itertools
type: predict
xp: 35
---

# Spiegazione
`itertools` è la cassetta degli attrezzi per lavorare con sequenze e iteratori:

- `chain(a, b)` concatena più sequenze
- `product("ab", repeat=2)` tutte le combinazioni con ripetizione (prodotto cartesiano)
- `permutations([1, 2, 3], 2)` le disposizioni ordinate di 2 elementi
- `combinations([1, 2, 3], 2)` le combinazioni senza ordine
- `groupby(dati, key)` raggruppa elementi **consecutivi** con la stessa chiave
- `accumulate([1, 2, 3])` somme progressive: 1, 3, 6
- `islice`, `count`, `cycle`, `zip_longest`…

# Esempio
```python
from itertools import combinations
print(list(combinations("abc", 2)))   # [('a', 'b'), ('a', 'c'), ('b', 'c')]
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```python
from itertools import chain, accumulate, groupby, permutations, product

print(list(chain([1, 2], (3,), "ab")))
print(list(accumulate([3, 1, 4, 1])))
print(len(list(permutations("abc"))), len(list(product([0, 1], repeat=3))))
for chiave, gruppo in groupby("aaabccaa"):
    print(chiave, len(list(gruppo)), end=" ")
print()
```

# Suggerimenti
1. `chain` scorre anche le stringhe, carattere per carattere.
2. `accumulate` restituisce le somme parziali: 3, 3+1, 3+1+4…
3. Le permutazioni di 3 elementi sono 3! = 6; `product([0,1], repeat=3)` dà 2³ = 8 tuple. `groupby` raggruppa solo i caratteri **consecutivi** uguali: le ultime "aa" formano un gruppo a parte.

# Soluzione
```
[1, 2, 3, 'a', 'b']
[3, 4, 8, 9]
6 8
a 3 b 1 c 2 a 2
```
