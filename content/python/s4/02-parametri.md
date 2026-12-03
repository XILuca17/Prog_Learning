---
title: "Parametri"
type: code
xp: 25
---

# Spiegazione
I **parametri** sono i valori che passi alla funzione, scritti tra le parentesi:

```python
def saluta(nome):
    print(f"Ciao {nome}!")

saluta("Ada")   # Ciao Ada!
```

Con più parametri si separano con virgole: `def somma(a, b):`.

# Esempio
```python
def ripeti(parola, volte):
    print(parola * volte)

ripeti("ah", 3)
```

# Esercizio
Definisci `presenta(nome, classe)` che stampa `Sono Ada, la maga` (con i valori ricevuti). Poi chiamala con `"Ada"` e `"maga"`.

# Codice
```python
# scrivi qui
```

# Test
```python
check("stampa giusta", "Sono Ada, la maga" in OUTPUT, "atteso: Sono Ada, la maga")
import io, contextlib
b = io.StringIO()
with contextlib.redirect_stdout(b):
    presenta("Bob", "spia")
check("usa i parametri", "Sono Bob, la spia" in b.getvalue(), "con Bob e spia deve stampare: Sono Bob, la spia")
```

# Suggerimenti
1. Due parametri tra le parentesi: `def presenta(nome, classe):`
2. Usa una f-string: `f"Sono {nome}, la {classe}"`.

# Soluzione
```python
def presenta(nome, classe):
    print(f"Sono {nome}, la {classe}")


presenta("Ada", "maga")
```
