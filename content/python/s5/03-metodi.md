---
title: "Metodi delle stringhe"
type: code
xp: 25
---

# Spiegazione
Le stringhe hanno **metodi**, funzioni che si chiamano con il punto:

```python
"  Ciao  ".strip()     # 'Ciao' (toglie gli spazi ai lati)
"ciao".upper()         # 'CIAO'
"CIAO".lower()         # 'ciao'
"ciao mondo".title()   # 'Ciao Mondo'
```

Non modificano la stringa: ne restituiscono una nuova.

# Esempio
```python
print("  drago rosso ".strip().title())
```

# Esercizio
Definisci `pulisci(nome)`: toglie gli spazi ai lati e mette in maiuscolo solo l'iniziale di ogni parola (`"  ada lovelace "` → `"Ada Lovelace"`).

# Codice
```python
# scrivi qui
```

# Test
```python
eq("ada lovelace", pulisci("  ada lovelace "), "Ada Lovelace")
eq("già pulito", pulisci("Bob"), "Bob")
```

# Suggerimenti
1. I metodi si possono concatenare: `nome.strip().title()`.
2. Ricordati il `return`.

# Soluzione
```python
def pulisci(nome):
    return nome.strip().title()
```
