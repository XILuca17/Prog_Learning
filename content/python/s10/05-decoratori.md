---
title: "Decoratori"
type: code
xp: 25
---

# Spiegazione
Un **decoratore** è una funzione che "avvolge" un'altra funzione per aggiungerle qualcosa, e si applica con `@`:

```python
def urlando(f):
    def nuova(*args):
        return f(*args).upper()
    return nuova

@urlando
def saluta(nome):
    return f"ciao {nome}"

saluta("ada")   # 'CIAO ADA'
```

# Esempio
```python
def doppio(f):
    def g(x):
        return f(x) * 2
    return g

@doppio
def piu_uno(x):
    return x + 1

print(piu_uno(3))
```

# Esercizio
Scrivi il decoratore `conta_chiamate` che aggiunge alla funzione decorata un attributo `chiamate` con il numero di volte che è stata chiamata.

# Codice
```python
# scrivi qui
```

# Test
```python
@conta_chiamate
def somma(a, b):
    return a + b

eq("funziona", somma(2, 3), 5)
somma(1, 1)
eq("chiamate", somma.chiamate, 2)
```

# Suggerimenti
1. Dentro il decoratore definisci `nuova(*args, **kwargs)` e restituiscila.
2. Usa un attributo della funzione: `nuova.chiamate = 0`, poi `+= 1` a ogni chiamata.

# Soluzione
```python
def conta_chiamate(f):
    def nuova(*args, **kwargs):
        nuova.chiamate += 1
        return f(*args, **kwargs)
    nuova.chiamate = 0
    return nuova
```
