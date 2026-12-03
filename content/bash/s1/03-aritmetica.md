---
title: "Fare i conti: $(( ))"
type: code
xp: 25
---

# Spiegazione
Bash calcola solo con numeri **interi**, dentro `$(( ))`. `/` è la divisione intera e `%` il resto:

```bash
echo $(( 3 * 7 ))     # 21
echo $(( 17 / 5 ))    # 3
oro=50
oro=$(( oro + 10 ))   # dentro $(( )) il $ si può omettere
```

Per farlo controllare dal gioco, scriverai delle **funzioni** che stampano il risultato con `echo`:

```bash
doppio() {
  echo $(( $1 * 2 ))
}
```

`$1` è il primo argomento: `doppio 5` stampa `10`.

# Esempio
```bash
monete=20
monete=$(( monete + 15 ))
echo $(( monete * 2 ))
```

# Esercizio
Scrivi la funzione `minuti_avanzati` che riceve un numero di minuti e stampa i minuti che restano tolte le ore piene, e `ore` che stampa quante ore piene ci sono.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "135 minuti" "$(minuti_avanzati 135)" "15"
eq "60 minuti" "$(minuti_avanzati 60)" "0"
eq "ore" "$(ore 135)" "2"
```

# Suggerimenti
1. `echo $(( $1 % 60 ))`
2. `echo $(( $1 / 60 ))`

# Soluzione
```bash
minuti_avanzati() {
  echo $(( $1 % 60 ))
}

ore() {
  echo $(( $1 / 60 ))
}
```
