---
title: Cicli for e while
type: predict
xp: 25
---

# Spiegazione
Il ciclo `for` scorre una lista di parole:

```bash
for frutto in mela pera kiwi; do
  echo "Mi piace la $frutto"
done
```

Per contare si può usare la forma "stile C" oppure `while`:

```bash
for (( i = 1; i <= 3; i++ )); do echo $i; done

n=3
while [ $n -gt 0 ]; do
  echo $n
  n=$(( n - 1 ))
done
```

`echo -n` non va a capo.

# Esempio
```bash
somma=0
for x in 1 2 3; do
  somma=$(( somma + x ))
done
echo $somma
```

# Esercizio
Prevedi esattamente cosa stampa lo script.

# Codice
```bash
for animale in gatto cane; do
  echo "Ciao $animale"
done
n=1
while [ $n -lt 20 ]; do
  n=$(( n * 3 ))
done
echo "n vale $n"
totale=0
for (( i = 1; i <= 4; i++ )); do
  totale=$(( totale + i * 2 ))
done
echo "totale: $totale"
```

# Suggerimenti
1. Il primo ciclo stampa una riga per ogni animale.
2. n vale 1, poi 3, poi 9, poi 27: a quel punto `27 < 20` è falso e il ciclo si ferma.
3. Il totale è 2 + 4 + 6 + 8.

# Soluzione
```
Ciao gatto
Ciao cane
n vale 27
totale: 20
```
