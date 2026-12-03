---
title: "Il ciclo for"
type: code
xp: 25
---

# Spiegazione
`for` ripete per ogni elemento di una lista di parole. `{1..5}` crea la lista dei numeri da 1 a 5:

```bash
for frutto in mela pera banana; do
  echo "Mi piace la $frutto"
done
for i in {1..3}; do
  echo "giro $i"
done
```

# Esempio
```bash
for colore in rosso verde blu; do
  echo "$colore"
done
```

# Esercizio
Stampa i numeri da 1 a 5, uno per riga.

# Codice
```bash
# scrivi qui
```

# Output atteso
```
1
2
3
4
5
```

# Suggerimenti
1. `for i in {1..5}; do`
2. Chiudi con `done`.

# Soluzione
```bash
for i in {1..5}; do
  echo "$i"
done
```
