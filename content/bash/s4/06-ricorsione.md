---
title: "Ricorsione"
type: code
xp: 25
---

# Spiegazione
Una funzione può chiamare **sé stessa** su un problema più piccolo, fino a un caso base:

```bash
fattoriale() {
  if [ "$1" -le 1 ]; then
    echo 1
  else
    echo $(( $1 * $(fattoriale $(( $1 - 1 ))) ))
  fi
}
```

# Esempio
```bash
conto() {
  if [ "$1" -lt 1 ]; then return; fi
  echo "$1"
  conto $(( $1 - 1 ))
}
conto 3
```

# Esercizio
Scrivi in modo ricorsivo `potenza` (base, esponente) e `mcd` (algoritmo di Euclide: `mcd a b` = `mcd b (a % b)`, e se b è 0 il risultato è a).

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "2^10" "$(potenza 2 10)" "1024"
eq "3^0" "$(potenza 3 0)" "1"
eq "12 e 18" "$(mcd 12 18)" "6"
eq "17 e 5" "$(mcd 17 5)" "1"
eq "con 0" "$(mcd 7 0)" "7"
```

# Suggerimenti
1. `potenza`: caso base esponente 0.
2. `mcd`: caso base `$2` uguale a 0.

# Soluzione
```bash
potenza() {
  if [ "$2" -eq 0 ]; then
    echo 1
  else
    echo $(( $1 * $(potenza "$1" $(( $2 - 1 ))) ))
  fi
}

mcd() {
  if [ "$2" -eq 0 ]; then
    echo "$1"
  else
    mcd "$2" $(( $1 % $2 ))
  fi
}
```
