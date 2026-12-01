---
title: Ordinare con key e lambda
type: order
xp: 30
---

# Spiegazione
`sorted(sequenza)` restituisce una **nuova** lista ordinata; `lista.sort()` ordina la lista stessa.

Con `key=` scegli **in base a cosa** ordinare, passando una funzione. Spesso si usa una **lambda**, una funzione anonima di una riga:

```python
parole = ["kiwi", "banana", "fico"]
sorted(parole, key=len)                  # per lunghezza
sorted(parole, key=lambda p: p[-1])      # per ultima lettera
sorted(numeri, reverse=True)             # decrescente
```

Per ordinare con **più criteri** la key restituisce una tupla: `key=lambda s: (-s["punti"], s["nome"])` → punti decrescenti, a parità nome crescente.

# Esempio
```python
eroi = [("Ada", 9), ("Bob", 7), ("Cid", 9)]
print(sorted(eroi, key=lambda e: (-e[1], e[0])))
# [('Ada', 9), ('Cid', 9), ('Bob', 7)]
```

# Esercizio
Riordina le righe della funzione `classifica(giocatori)`: riceve un dizionario `nome → punti` e restituisce le righe di testo della classifica, dai punti più alti (a parità, in ordine alfabetico), nel formato `"1. Ada (9)"`.

# Codice
```python
def classifica(giocatori):
    ordinati = sorted(giocatori.items(), key=lambda g: (-g[1], g[0]))
    righe = []
    for posizione, (nome, punti) in enumerate(ordinati, start=1):
        righe.append(f"{posizione}. {nome} ({punti})")
    return righe
```

# Test
```python
eq("classifica", classifica({"Bob": 7, "Ada": 9, "Cid": 9}), ["1. Ada (9)", "2. Cid (9)", "3. Bob (7)"])
eq("vuota", classifica({}), [])
```

# Suggerimenti
1. Prima si ordina, poi si prepara la lista vuota `righe`, poi il ciclo.
2. `enumerate(..., start=1)` dà la posizione partendo da 1.
3. Il `return` sta fuori dal ciclo, con lo stesso rientro del `for`.

# Soluzione
```python
def classifica(giocatori):
    ordinati = sorted(giocatori.items(), key=lambda g: (-g[1], g[0]))
    righe = []
    for posizione, (nome, punti) in enumerate(ordinati, start=1):
        righe.append(f"{posizione}. {nome} ({punti})")
    return righe
```
