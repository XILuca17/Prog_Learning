---
title: Liste e dizionari
type: code
topic: strutture dati
xp: 30
---

# Spiegazione
Una **lista** contiene più valori in ordine: `zaino = ["spada", "pozione"]`.

- `zaino[0]` è il primo elemento (si conta da 0!)
- `zaino.append("mappa")` aggiunge in fondo
- `len(zaino)` dice quanti elementi ci sono

Un **dizionario** associa **chiavi** a **valori**: `prezzi = {"spada": 30, "pozione": 5}`.

- `prezzi["spada"]` vale 30
- `prezzi["scudo"] = 20` aggiunge o modifica
- `for nome, prezzo in prezzi.items():` scorre coppie chiave-valore

# Esempio
```python
punteggi = {"Ada": 7, "Linus": 9}
punteggi["Grace"] = 8
for nome, p in punteggi.items():
    print(nome, p)
migliori = [n for n, p in punteggi.items() if p >= 8]
print(migliori)   # ['Linus', 'Grace']
```

# Esercizio
Scrivi `conta_parole(frase)` che restituisce un **dizionario** con quante volte compare ogni parola. Ignora maiuscole/minuscole.

```python
conta_parole("Il gatto e il topo")
# {'il': 2, 'gatto': 1, 'e': 1, 'topo': 1}
```

Suggerimento: `frase.lower().split()` trasforma la frase in una lista di parole minuscole.

# Codice
```python
def conta_parole(frase):
    conteggi = {}
    # scrivi qui
    return conteggi
```

# Test
```python
eq("frase semplice", conta_parole("Il gatto e il topo"), {"il": 2, "gatto": 1, "e": 1, "topo": 1})
eq("frase vuota", conta_parole(""), {})
eq("ripetizioni", conta_parole("bip bip BIP bop"), {"bip": 3, "bop": 1})
```

# Suggerimenti
1. Scorri le parole con `for parola in frase.lower().split():`.
2. Se la parola è già nel dizionario (`if parola in conteggi:`) aumenta di 1, altrimenti mettila a 1.
3. In alternativa: `conteggi[parola] = conteggi.get(parola, 0) + 1`.

# Soluzione
```python
def conta_parole(frase):
    conteggi = {}
    for parola in frase.lower().split():
        conteggi[parola] = conteggi.get(parola, 0) + 1
    return conteggi
```
