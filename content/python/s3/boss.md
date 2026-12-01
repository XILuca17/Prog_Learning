---
title: "Boss: la fabbrica di incantesimi"
type: boss
xp: 140
---

# Spiegazione
Lo Stregone delle Funzioni ti sfida: dovrai creare funzioni che creano altre funzioni! Userai **closure, decoratori, `*args`/`**kwargs` e ricorsione**.

# Esempio
```python
def potenza(esp):
    return lambda base: base ** esp

quadrato = potenza(2)
print(quadrato(9))   # 81
```

# Esercizio
Costruisci gli strumenti dello Stregone: un contatore di mana, un decoratore di memoria e un risolutore ricorsivo.

# Codice
```python
def crea_mana(iniziale):
    pass


def memorizza(f):
    pass


def combinazioni(monete, totale):
    pass
```

# Fase 1
Scrivi `crea_mana(iniziale)`: restituisce una funzione `lancia(costo)` che toglie il costo dal mana e restituisce il mana rimasto; se il mana non basta non toglie nulla e restituisce `-1`.

# Test 1
```python
lancia = crea_mana(10)
eq("primo incantesimo", lancia(3), 7)
eq("secondo", lancia(5), 2)
eq("troppo costoso", lancia(4), -1)
eq("mana intatto", lancia(2), 0)
altro = crea_mana(1)
eq("mana separato", altro(1), 0)
```

# Fase 2
Scrivi il decoratore `memorizza(f)`: ricorda i risultati già calcolati per gli stessi argomenti (posizionali) e non richiama `f`. Aggiungi alla funzione decorata l'attributo `cache` (il dizionario usato).

# Test 2
```python
chiamate = []

@memorizza
def lento(x, y):
    chiamate.append((x, y))
    return x * y

eq("risultato", lento(3, 4), 12)
eq("dalla cache", lento(3, 4), 12)
eq("chiamata una volta", len(chiamate), 1)
lento(2, 2)
eq("cache con due voci", len(lento.cache), 2)
```

# Fase 3
Scrivi `combinazioni(monete, totale)`: in quanti modi diversi si può ottenere `totale` usando le monete (ognuna disponibile infinite volte, l'ordine non conta). Usa la ricorsione.

# Test 3
```python
eq("5 con 1 e 2", combinazioni([1, 2], 5), 3)
eq("totale zero", combinazioni([1, 2], 0), 1)
eq("impossibile", combinazioni([5], 3), 0)
eq("4 con 1, 2, 3", combinazioni([1, 2, 3], 4), 4)
```

# Suggerimenti
1. In `crea_mana` usa una variabile `mana` nella funzione esterna e `nonlocal mana` in quella interna.
2. In `memorizza` crea `cache = {}` e una funzione interna che controlla `if args in cache`. Assegna `interna.cache = cache` prima del `return`.
3. Per `combinazioni`: se il totale è 0 c'è 1 modo; se è negativo o non ci sono monete, 0 modi; altrimenti somma i modi che **usano** la prima moneta (`combinazioni(monete, totale - monete[0])`) e quelli che **non** la usano (`combinazioni(monete[1:], totale)`).

# Soluzione
```python
def crea_mana(iniziale):
    mana = iniziale
    def lancia(costo):
        nonlocal mana
        if costo > mana:
            return -1
        mana -= costo
        return mana
    return lancia


def memorizza(f):
    cache = {}
    def interna(*args):
        if args not in cache:
            cache[args] = f(*args)
        return cache[args]
    interna.cache = cache
    return interna


def combinazioni(monete, totale):
    if totale == 0:
        return 1
    if totale < 0 or not monete:
        return 0
    return combinazioni(monete, totale - monete[0]) + combinazioni(monete[1:], totale)
```
