---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene. Tre funzioni sulle stringhe, una sotto l'altra.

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
Scrivi `acronimo(frase)`: le iniziali maiuscole delle parole (`"portable network graphics"` → `"PNG"`).

# Test 1
```python
eq("PNG", acronimo("portable network graphics"), "PNG")
eq("spazi", acronimo("  ciao  mondo "), "CM")
```

# Suggerimenti 1
1. `frase.split()` e poi la prima lettera di ogni parola.
2. `"".join(p[0] for p in frase.split()).upper()`

# Fase 2
Scrivi `palindroma(s)`: vera se la stringa, senza spazi e in minuscolo, si legge uguale al contrario.

# Test 2
```python
eq("anna", palindroma("Anna"), True)
eq("frase", palindroma("I topi non avevano nipoti"), True)
eq("no", palindroma("pixel"), False)
```

# Suggerimenti 2
1. `pulita = s.replace(" ", "").lower()`
2. `pulita == pulita[::-1]`

# Fase 3
Scrivi `parola_piu_lunga(frase)`: la parola più lunga (a parità la prima).

# Test 3
```python
eq("lunga", parola_piu_lunga("il drago dormiva sereno"), "dormiva")
eq("parità", parola_piu_lunga("re su"), "re")
```

# Suggerimenti 3
1. Scorri `frase.split()` tenendo la migliore.
2. Aggiorna solo se `len(p) > len(migliore)`.

# Suggerimenti
1. `frase.split()` e poi la prima lettera di ogni parola.
2. `"".join(p[0] for p in frase.split()).upper()`

# Soluzione
```python
def acronimo(frase):
    return "".join(p[0] for p in frase.split()).upper()


def palindroma(s):
    pulita = s.replace(" ", "").lower()
    return pulita == pulita[::-1]


def parola_piu_lunga(frase):
    migliore = ""
    for p in frase.split():
        if len(p) > len(migliore):
            migliore = p
    return migliore
```
