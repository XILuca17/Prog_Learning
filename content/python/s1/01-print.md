---
title: "Stampare con print"
type: code
xp: 25
---

# Spiegazione
`print(...)` mostra un messaggio sullo schermo. Il **testo** va tra virgolette:

```python
print("Ciao!")
```

Ogni `print` va a capo da solo. Puoi usare virgolette doppie `"…"` o singole `'…'`.

# Esempio
```python
print("Benvenuto in PixelCode")
print('Si parte!')
```

# Esercizio
Scrivi un programma che stampi esattamente la riga `Ciao, mondo!`

# Codice
```python
# scrivi qui
```

# Test
```python
check("stampa Ciao, mondo!", OUTPUT.strip() == "Ciao, mondo!", "atteso: Ciao, mondo!")
```

# Suggerimenti
1. Il testo va tra virgolette dentro le parentesi.
2. Attenzione a maiuscole, virgola e punto esclamativo: `print("Ciao, mondo!")`

# Soluzione
```python
print("Ciao, mondo!")
```
