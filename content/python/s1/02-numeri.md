---
title: "Testo e numeri"
type: code
xp: 25
---

# Spiegazione
Python distingue il **testo** (stringhe, tra virgolette) dai **numeri** (senza virgolette):

```python
print(7 + 3)      # 10: è un calcolo
print("7 + 3")    # 7 + 3: è solo testo
```

`print` può stampare più cose separate da virgole: le mette sulla stessa riga con uno spazio in mezzo.

# Esempio
```python
print("Punti:", 40 + 2)
```

# Esercizio
Stampa su una sola riga il testo `Risultato:` seguito dal **calcolo** di `12 * 8` (deve uscire `Risultato: 96`).

# Codice
```python
# scrivi qui
```

# Test
```python
check("stampa Risultato: 96", OUTPUT.strip() == "Risultato: 96", "atteso: Risultato: 96")
```

# Suggerimenti
1. Due argomenti per `print`: il testo e il calcolo, separati da una virgola.
2. `print("Risultato:", 12 * 8)`

# Soluzione
```python
print("Risultato:", 12 * 8)
```
