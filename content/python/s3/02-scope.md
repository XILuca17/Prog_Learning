---
title: Scope e closure
type: predict
xp: 30
---

# Spiegazione
Lo **scope** è la zona in cui una variabile esiste. Una variabile creata dentro una funzione è **locale**: fuori non si vede.

Python cerca i nomi in quest'ordine (regola **LEGB**): Locale, funzione che la racchiude (Enclosing), Globale, Built-in.

- `global x` permette di modificare una variabile globale dentro una funzione
- `nonlocal x` permette di modificare una variabile della funzione esterna

Una **closure** è una funzione interna che "ricorda" le variabili della funzione esterna anche dopo che questa è finita.

# Esempio
```python
def crea_moltiplicatore(k):
    def moltiplica(x):
        return x * k      # k è ricordato
    return moltiplica

triplo = crea_moltiplicatore(3)
print(triplo(5))   # 15
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```python
x = "globale"

def contatore():
    n = 0
    def incrementa():
        nonlocal n
        n += 1
        return n
    return incrementa

def prova():
    x = "locale"
    return x

c1 = contatore()
c2 = contatore()
print(c1(), c1(), c1())
print(c2())
print(prova(), x)
```

# Suggerimenti
1. Ogni chiamata a `contatore()` crea un `n` nuovo: `c1` e `c2` hanno contatori separati.
2. `nonlocal n` fa sì che `incrementa` modifichi la `n` della funzione esterna, che viene ricordata tra una chiamata e l'altra.
3. La `x` dentro `prova` è locale e non tocca quella globale.

# Soluzione
```
1 2 3
1
locale globale
```
