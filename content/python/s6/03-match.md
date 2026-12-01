---
title: match-case
type: bug
xp: 35
---

# Spiegazione
Da Python 3.10 esiste il **pattern matching** con `match`/`case`: confronta un valore con dei modelli e può anche "smontare" le strutture.

```python
def descrivi(comando):
    match comando.split():
        case ["vai", direzione]:
            return f"Vado a {direzione}"
        case ["prendi", *oggetti]:
            return f"Prendo {len(oggetti)} oggetti"
        case ["esci" | "quit"]:
            return "Ciao!"
        case _:
            return "Non capisco"
```

- `case _` cattura tutto il resto
- `|` indica alternative
- si possono aggiungere condizioni con `if` (guardia): `case [x, y] if x == y:`
- funziona anche con dizionari (`case {"tipo": "click", "x": x}`) e classi

# Esempio
```python
match punto:
    case (0, 0):
        print("origine")
    case (x, 0):
        print(f"sull'asse x in {x}")
```

# Esercizio
La funzione `area(forma)` riceve un dizionario e deve calcolarne l'area: cerchio `{"tipo": "cerchio", "r": r}` (usa `3.14 * r * r`), rettangolo `{"tipo": "rettangolo", "b": b, "h": h}`, quadrato `{"tipo": "quadrato", "lato": l}`. Per le forme sconosciute restituisce `None`. Correggi i bug.

# Codice
```python
def area(forma):
    match forma:
        case {"tipo": "cerchio", "r": r}:
            return 3.14 * r * r
        case _:
            return None
        case {"tipo": "rettangolo", "b": b, "h": h}:
            return b * h
        case {"tipo": "quadrato", "lato": lato}:
            return lato + lato
```

# Test
```python
eq("cerchio", area({"tipo": "cerchio", "r": 2}), 12.56)
eq("rettangolo", area({"tipo": "rettangolo", "b": 3, "h": 4}), 12)
eq("quadrato", area({"tipo": "quadrato", "lato": 5}), 25)
eq("sconosciuta", area({"tipo": "esagono"}), None)
```

# Suggerimenti
1. `case _` cattura tutto: se viene prima degli altri casi, quelli non verranno mai provati. Python lo segnala proprio come errore di sintassi.
2. L'area del quadrato è lato × lato.

# Soluzione
```python
def area(forma):
    match forma:
        case {"tipo": "cerchio", "r": r}:
            return 3.14 * r * r
        case {"tipo": "rettangolo", "b": b, "h": h}:
            return b * h
        case {"tipo": "quadrato", "lato": lato}:
            return lato * lato
        case _:
            return None
```
