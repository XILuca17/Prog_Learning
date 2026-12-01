---
title: Slicing
type: fill
xp: 25
---

# Spiegazione
Lo **slicing** estrae un pezzo di una lista o di una stringa con `[inizio:fine:passo]`:

- `s[2:5]` → dalla posizione 2 alla 4 (la fine è **esclusa**)
- `s[:3]` → i primi 3; `s[3:]` → dal quarto in poi
- `s[-2:]` → gli ultimi 2 (gli indici negativi contano dalla fine)
- `s[::2]` → uno sì e uno no; `s[::-1]` → al contrario

Lo slicing crea sempre una **copia**: la lista originale non cambia.

# Esempio
```python
parola = "programmare"
print(parola[:3], parola[-4:], parola[::-1])
# pro mare erammargorp
```

# Esercizio
Completa le funzioni usando solo lo slicing:

- `primi_tre(s)` → i primi 3 elementi
- `senza_estremi(s)` → tutto tranne il primo e l'ultimo
- `rovescia(s)` → al contrario
- `pari(s)` → gli elementi in posizione 0, 2, 4…

# Codice
```python
def primi_tre(s):
    return s[___]

def senza_estremi(s):
    return s[___]

def rovescia(s):
    return s[___]

def pari(s):
    return s[___]
```

# Test
```python
eq("primi tre", primi_tre([5, 6, 7, 8, 9]), [5, 6, 7])
eq("primi tre di una stringa", primi_tre("python"), "pyt")
eq("senza estremi", senza_estremi([1, 2, 3, 4]), [2, 3])
eq("senza estremi stringa", senza_estremi("<ciao>"), "ciao")
eq("rovescia", rovescia("radar!"), "!radar")
eq("pari", pari([0, 1, 2, 3, 4, 5]), [0, 2, 4])
```

# Suggerimenti
1. Dall'inizio fino alla posizione 3 esclusa: `:3`.
2. Dalla posizione 1 fino all'ultimo escluso: `1:-1`.
3. Passo negativo per andare al contrario (`::-1`), passo 2 per saltare un elemento (`::2`).

# Soluzione
```python
def primi_tre(s):
    return s[:3]

def senza_estremi(s):
    return s[1:-1]

def rovescia(s):
    return s[::-1]

def pari(s):
    return s[::2]
```
