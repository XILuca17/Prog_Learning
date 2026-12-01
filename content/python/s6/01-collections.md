---
title: collections
type: code
xp: 35
---

# Spiegazione
Il modulo `collections` offre strutture dati già pronte e molto comode:

- `Counter` conta gli elementi: `Counter("banana")` → `{'a': 3, 'n': 2, 'b': 1}`; `.most_common(2)` dà i più frequenti
- `defaultdict(list)` crea automaticamente un valore predefinito per le chiavi nuove
- `deque` è una coda veloce da entrambi i lati: `appendleft`, `popleft`; con `maxlen` tiene solo gli ultimi N elementi
- `namedtuple` crea tuple con campi dal nome: `Punto = namedtuple("Punto", "x y")`

# Esempio
```python
from collections import Counter, defaultdict, deque

print(Counter(["a", "b", "a"]).most_common(1))   # [('a', 2)]
gruppi = defaultdict(list)
gruppi["frutta"].append("mela")                   # niente KeyError
ultimi = deque([1, 2, 3], maxlen=2)               # deque([2, 3])
```

# Esercizio
Scrivi usando `collections`:

1. `lettera_piu_comune(testo)` → la lettera (solo `isalpha`, in minuscolo) più frequente; a parità, quella che compare prima nel testo
2. `per_iniziale(parole)` → dizionario normale `iniziale → lista di parole` nell'ordine originale
3. `ultimi(n, valori)` → la lista degli ultimi `n` valori

# Codice
```python
from collections import Counter, defaultdict, deque


def lettera_piu_comune(testo):
    pass


def per_iniziale(parole):
    pass


def ultimi(n, valori):
    pass
```

# Test
```python
eq("lettera più comune", lettera_piu_comune("Banana!"), "a")
eq("parità: la prima", lettera_piu_comune("xyyx"), "x")
eq("per iniziale", per_iniziale(["ape", "bue", "asino"]), {"a": ["ape", "asino"], "b": ["bue"]})
eq("ultimi", ultimi(2, range(10)), [8, 9])
eq("meno valori di n", ultimi(5, [1]), [1])
```

# Suggerimenti
1. `Counter(c for c in testo.lower() if c.isalpha()).most_common(1)[0][0]`: a parità `Counter` mantiene l'ordine di primo inserimento.
2. Con `defaultdict(list)` puoi fare subito `d[p[0]].append(p)`; alla fine converti con `dict(d)`.
3. `list(deque(valori, maxlen=n))`.

# Soluzione
```python
from collections import Counter, defaultdict, deque


def lettera_piu_comune(testo):
    return Counter(c for c in testo.lower() if c.isalpha()).most_common(1)[0][0]


def per_iniziale(parole):
    d = defaultdict(list)
    for p in parole:
        d[p[0]].append(p)
    return dict(d)


def ultimi(n, valori):
    return list(deque(valori, maxlen=n))
```
