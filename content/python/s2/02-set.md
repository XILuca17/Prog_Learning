---
title: Insiemi (set)
type: code
xp: 25
---

# Spiegazione
Un **set** è una collezione **senza duplicati** e **senza ordine**. È velocissimo per chiedere "c'è questo elemento?".

```python
visti = {"mela", "pera"}
visti.add("mela")          # nessun effetto: c'è già
"pera" in visti            # True
set([1, 1, 2, 3, 3])       # {1, 2, 3}
```

Operazioni da insiemistica:

- `a | b` unione, `a & b` intersezione
- `a - b` differenza (in `a` ma non in `b`), `a ^ b` differenza simmetrica

Attenzione: `{}` è un dizionario vuoto; un set vuoto si scrive `set()`.

# Esempio
```python
python = {"Ada", "Bob", "Cid"}
js = {"Bob", "Dea"}
print(sorted(python & js))   # ['Bob']
print(sorted(python - js))   # ['Ada', 'Cid']
```

# Esercizio
Scrivi tre funzioni:

1. `unici(lista)` → quanti valori **diversi** contiene la lista
2. `in_comune(a, b)` → la lista **ordinata** degli elementi presenti in entrambe le liste
3. `solo_in_uno(a, b)` → la lista **ordinata** degli elementi che stanno in una sola delle due liste

# Codice
```python
def unici(lista):
    pass


def in_comune(a, b):
    pass


def solo_in_uno(a, b):
    pass
```

# Test
```python
eq("unici", unici([1, 2, 2, 3, 3, 3]), 3)
eq("unici lista vuota", unici([]), 0)
eq("in comune", in_comune(["a", "b", "c"], ["c", "a", "z"]), ["a", "c"])
eq("niente in comune", in_comune([1, 2], [3]), [])
eq("solo in uno", solo_in_uno([1, 2, 3], [2, 3, 4]), [1, 4])
eq("con duplicati", solo_in_uno([1, 1, 5], [5, 6, 6]), [1, 6])
```

# Suggerimenti
1. `len(set(lista))` conta i valori distinti.
2. Converti le liste in set, usa `&` e poi `sorted(...)` per avere una lista ordinata.
3. Gli elementi in uno solo dei due insiemi si ottengono con `^`.

# Soluzione
```python
def unici(lista):
    return len(set(lista))


def in_comune(a, b):
    return sorted(set(a) & set(b))


def solo_in_uno(a, b):
    return sorted(set(a) ^ set(b))
```
