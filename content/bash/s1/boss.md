---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti.

# Esempio
```bash
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```bash
# scrivi qui le funzioni
```

# Fase 1
Scrivi la funzione `totale` che riceve prezzo e quantità e stampa il totale.

# Test 1
```bash
eq "totale" "$(totale 12 5)" "60"
```

# Suggerimenti 1
1. `echo $(( $1 * $2 ))`
2. `$1` è il prezzo, `$2` la quantità.

# Fase 2
Aggiungi `scontato` che riceve prezzo e sconto (in percentuale) e stampa il prezzo scontato (intero, arrotondato per difetto).

# Test 2
```bash
eq "20%" "$(scontato 50 20)" "40"
eq "15%" "$(scontato 10 15)" "8"
```

# Suggerimenti 2
1. `$(( $1 * (100 - $2) / 100 ))`
2. Moltiplica prima di dividere.

# Fase 3
Aggiungi `scontrino` che riceve quantità e prezzo e stampa `5 pozioni x 12 = 60`.

# Test 3
```bash
eq "scontrino" "$(scontrino 5 12)" "5 pozioni x 12 = 60"
```

# Suggerimenti 3
1. Usa `$(totale "$2" "$1")`.
2. Attento all'ordine degli argomenti.

# Suggerimenti
1. `echo $(( $1 * $2 ))`
2. `$1` è il prezzo, `$2` la quantità.

# Soluzione
```bash
totale() {
  echo $(( $1 * $2 ))
}

scontato() {
  echo $(( $1 * (100 - $2) / 100 ))
}

scontrino() {
  echo "$1 pozioni x $2 = $(totale "$2" "$1")"
}
```
