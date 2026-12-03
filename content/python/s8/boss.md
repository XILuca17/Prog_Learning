---
title: "Boss: il validatore di incantesimi"
type: boss
xp: 120
---

# Spiegazione
Il boss rifiuta ogni dato sbagliato. Costruisci un piccolo validatore.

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
Crea l'eccezione `IncantesimoNonValido` e la funzione `leggi_potenza(testo)`: converte in intero; se non è un numero lancia `IncantesimoNonValido`.

# Test 1
```python
eq("numero", leggi_potenza("7"), 7)
try:
    leggi_potenza("forte")
    check("non numero", False, "deve lanciare IncantesimoNonValido")
except IncantesimoNonValido:
    check("non numero", True)
```

# Suggerimenti 1
1. Dentro `try` fai `int(testo)`.
2. Nell'`except ValueError` lancia `IncantesimoNonValido`.

# Fase 2
Scrivi `controlla(potenza)`: lancia `IncantesimoNonValido` se la potenza non è tra 1 e 10, altrimenti la restituisce.

# Test 2
```python
eq("valida", controlla(5), 5)
try:
    controlla(11)
    check("fuori intervallo", False, "11 non è valido")
except IncantesimoNonValido:
    check("fuori intervallo", True)
```

# Suggerimenti 2
1. `if not 1 <= potenza <= 10:`
2. Poi `raise IncantesimoNonValido(...)`.

# Fase 3
Scrivi `valida_tutti(testi)`: restituisce la lista delle potenze valide, **saltando** quelle che causano `IncantesimoNonValido`.

# Test 3
```python
eq("validi", valida_tutti(["3", "x", "12", "10"]), [3, 10])
```

# Suggerimenti 3
1. Per ogni testo: `try: controlla(leggi_potenza(t))`.
2. `except IncantesimoNonValido: continue`

# Suggerimenti
1. Dentro `try` fai `int(testo)`.
2. Nell'`except ValueError` lancia `IncantesimoNonValido`.

# Soluzione
```python
class IncantesimoNonValido(Exception):
    pass


def leggi_potenza(testo):
    try:
        return int(testo)
    except ValueError:
        raise IncantesimoNonValido("non è un numero")


def controlla(potenza):
    if not 1 <= potenza <= 10:
        raise IncantesimoNonValido("fuori intervallo")
    return potenza


def valida_tutti(testi):
    validi = []
    for t in testi:
        try:
            validi.append(controlla(leggi_potenza(t)))
        except IncantesimoNonValido:
            continue
    return validi
```
