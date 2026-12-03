---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Il boss abita in cima a una torre. Ogni fase richiede un ciclo diverso.

# Esempio
```python
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```python
# scrivi qui
```

# Fase 1
Scrivi `pari_fino(n)`: la lista dei numeri pari da 2 a n compreso.

# Test 1
```python
eq("fino a 10", pari_fino(10), [2, 4, 6, 8, 10])
eq("fino a 1", pari_fino(1), [])
```

# Suggerimenti 1
1. `range(2, n + 1, 2)`
2. Puoi usare un ciclo con `append` oppure `list(range(...))`.

# Fase 2
Scrivi `scale(piani)`: quante scale servono se ogni scala fa salire di 3 piani (l'ultima può salirne di meno). Usa un `while`.

# Test 2
```python
eq("10 piani", scale(10), 4)
eq("9 piani", scale(9), 3)
eq("0 piani", scale(0), 0)
```

# Suggerimenti 2
1. Parti da `saliti = 0` e `n = 0`.
2. `while saliti < piani: saliti += 3; n += 1`

# Fase 3
Scrivi `quadrato(n)`: una stringa di n righe con n `#` ciascuna, separate da `\n` (senza a capo finale).

# Test 3
```python
eq("2", quadrato(2), "##\n##")
eq("3", quadrato(3).count("#"), 9)
```

# Suggerimenti 3
1. Costruisci una lista di righe `"#" * n`.
2. `"\n".join(righe)` unisce le righe.

# Suggerimenti
1. `range(2, n + 1, 2)`
2. Puoi usare un ciclo con `append` oppure `list(range(...))`.

# Soluzione
```python
def pari_fino(n):
    return list(range(2, n + 1, 2))


def scale(piani):
    saliti = 0
    n = 0
    while saliti < piani:
        saliti += 3
        n += 1
    return n


def quadrato(n):
    righe = []
    for _ in range(n):
        righe.append("#" * n)
    return "\n".join(righe)
```
