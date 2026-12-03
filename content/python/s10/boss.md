---
title: "Boss: il Re Spettro dei pitoni"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss di Python usa ogni strumento. Tre fasi, una sotto l'altra.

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
Crea la dataclass `Voce` con `nome` (str) e `punti` (int), e la funzione `top(voci, n)` che restituisce i nomi degli `n` migliori (punti decrescenti, a parità per nome).

# Test 1
```python
v = [Voce("Bob", 5), Voce("Ada", 9), Voce("Cid", 9)]
eq("top 2", top(v, 2), ["Ada", "Cid"])
```

# Suggerimenti 1
1. `sorted(voci, key=lambda v: (-v.punti, v.nome))`
2. Poi i nomi dei primi n.

# Fase 2
Scrivi il generatore `a_blocchi(lista, k)` che produce la lista a pezzi di `k` elementi (l'ultimo può essere più corto).

# Test 2
```python
eq("blocchi", list(a_blocchi([1, 2, 3, 4, 5], 2)), [[1, 2], [3, 4], [5]])
```

# Suggerimenti 2
1. `for i in range(0, len(lista), k):`
2. `yield lista[i:i + k]`

# Fase 3
Scrivi il decoratore `memorizza` che ricorda i risultati già calcolati (in un dizionario per argomento) e usalo su `lenta(n)` = n * n con un contatore globale `calcoli` che conta le esecuzioni vere.

# Test 3
```python
calcoli = 0
eq("risultato", lenta(4), 16)
lenta(4)
lenta(4)
eq("una sola esecuzione", calcoli, 1)
```

# Suggerimenti 3
1. Nel decoratore: `memo = {}`; se `n in memo` restituisci `memo[n]`.
2. In `lenta`: `global calcoli` e `calcoli += 1`.

# Suggerimenti
1. `sorted(voci, key=lambda v: (-v.punti, v.nome))`
2. Poi i nomi dei primi n.

# Soluzione
```python
from dataclasses import dataclass


@dataclass
class Voce:
    nome: str
    punti: int


def top(voci, n):
    return [v.nome for v in sorted(voci, key=lambda v: (-v.punti, v.nome))[:n]]


def a_blocchi(lista, k):
    for i in range(0, len(lista), k):
        yield lista[i:i + k]


def memorizza(f):
    memo = {}

    def nuova(n):
        if n not in memo:
            memo[n] = f(n)
        return memo[n]
    return nuova


calcoli = 0


@memorizza
def lenta(n):
    global calcoli
    calcoli += 1
    return n * n
```
