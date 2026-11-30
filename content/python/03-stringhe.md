---
title: Stringhe e f-string
type: fill
topic: stringhe
xp: 20
---

# Spiegazione
Le **stringhe** sono testi. Puoi unirle con `+`, ripeterle con `*` e misurarle con `len()`.

Il modo più comodo per mettere valori dentro un testo è la **f-string**: scrivi una `f` prima delle virgolette e metti le variabili tra graffe `{ }`.

```python
nome = "Ada"
print(f"Ciao {nome}!")   # Ciao Ada!
```

Alcuni metodi utili: `.upper()` (tutto maiuscolo), `.lower()` (minuscolo), `.strip()` (toglie gli spazi ai lati).

# Esempio
```python
eroe = "pixel"
livello = 3
print(eroe.upper())                 # PIXEL
print(f"{eroe} è al livello {livello}")
print("ab" * 3, len("ciao"))       # ababab 4
```

# Esercizio
Completa gli spazi in modo che il programma stampi:

```output
Giocatore: LUNA
Livello 7 - 70 punti
```

# Codice
```python
nome = "luna"
livello = 7
print("Giocatore: " + nome.___())
print(___"Livello {livello} - {livello * ___} punti")
```

# Output atteso
```
Giocatore: LUNA
Livello 7 - 70 punti
```

# Suggerimenti
1. Il primo spazio è il metodo che rende **maiuscolo** un testo.
2. Per usare le graffe `{ }` dentro una stringa serve la lettera `f` subito prima delle virgolette.
3. 7 per quanto fa 70?

# Soluzione
```python
nome = "luna"
livello = 7
print("Giocatore: " + nome.upper())
print(f"Livello {livello} - {livello * 10} punti")
```
