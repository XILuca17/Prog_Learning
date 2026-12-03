---
title: "Leggere il codice"
type: predict
xp: 20
---

# Spiegazione
Ricorda: `$(( ))` fa conti interi; tra virgolette singole niente viene sostituito; `echo -n` non va a capo.

# Esempio
```bash
echo -n "a"
echo "b"
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```bash
x=7
y=2
echo $(( x / y ))
echo $(( x % y ))
echo "$x + $y = $(( x + y ))"
echo '$x'
echo "${x}0"
echo -n "A"
echo "B"
```

# Suggerimenti
1. `"${x}0"` diventa `70`.
2. `'$x'` resta scritto così.

# Soluzione
```
3
1
7 + 2 = 9
$x
70
AB
```
