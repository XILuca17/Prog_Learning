---
title: "Cicli annidati"
type: code
xp: 25
---

# Spiegazione
Un ciclo dentro l'altro. `echo -n` stampa senza andare a capo, `echo` da solo va a capo:

```bash
for r in 1 2; do
  for c in 1 2 3; do
    echo -n "$(( r * c )) "
  done
  echo
done
```

# Esempio
```bash
for i in 1 2 3; do
  echo -n "$i-"
done
echo
```

# Esercizio
Stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati**.

# Codice
```bash
# scrivi qui
```

# Output atteso
```
****
***
**
*
```

# Suggerimenti
1. Il ciclo esterno scende da 4 a 1.
2. Quello interno stampa `*` con `echo -n`.

# Soluzione
```bash
for (( r = 4; r >= 1; r-- )); do
  for (( c = 0; c < r; c++ )); do
    echo -n "*"
  done
  echo
done
```
