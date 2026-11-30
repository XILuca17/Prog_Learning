---
title: Bivi con if
type: bug
topic: condizioni
xp: 25
---

# Spiegazione
Con `if` il programma sceglie che strada prendere. La condizione è seguita da **due punti** `:` e il blocco da eseguire è **rientrato** di 4 spazi.

```python
if vite > 0:
    print("Gioca ancora")
elif vite == 0:
    print("Game over")
else:
    print("Impossibile!")
```

Confronti: `==` (uguale), `!=` (diverso), `<`, `>`, `<=`, `>=`. Puoi combinare con `and`, `or`, `not`.

Attenzione: `=` **assegna** un valore, `==` **confronta**.

# Esempio
```python
eta = 15
if eta >= 18:
    print("Maggiorenne")
else:
    print("Minorenne")
```

# Esercizio
La funzione `voto(punti)` deve restituire:

- `"oro"` se i punti sono **almeno** 90
- `"argento"` se sono almeno 60 (ma meno di 90)
- `"bronzo"` in tutti gli altri casi

C'è un bug: con 90 punti dà la medaglia sbagliata, e anche con 60. Trovalo e correggilo.

# Codice
```python
def voto(punti):
    if punti > 90:
        return "oro"
    elif punti > 60:
        return "argento"
    else:
        return "bronzo"

print(voto(95), voto(75), voto(10))
```

# Test
```python
eq("95 punti → oro", voto(95), "oro")
eq("90 punti → oro", voto(90), "oro")
eq("89 punti → argento", voto(89), "argento")
eq("60 punti → argento", voto(60), "argento")
eq("59 punti → bronzo", voto(59), "bronzo")
eq("0 punti → bronzo", voto(0), "bronzo")
```

# Suggerimenti
1. "Almeno 90" significa che anche 90 va bene. Quale confronto include il 90?
2. `>` esclude il numero stesso, `>=` lo include.

# Soluzione
```python
def voto(punti):
    if punti >= 90:
        return "oro"
    elif punti >= 60:
        return "argento"
    else:
        return "bronzo"

print(voto(95), voto(75), voto(10))
```
