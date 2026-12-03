---
title: "Argomenti: $1, $2, $#"
type: code
xp: 25
---

# Spiegazione
Dentro una funzione, `$1`, `$2`… sono gli argomenti e `$#` è **quanti** sono:

```bash
saluta() {
  echo "Ciao $1, hai $2 anni ($# argomenti)"
}
saluta Ada 12
```

# Esempio
```bash
presenta() {
  echo "$1 il $2"
}
presenta Merlo mago
```

# Esercizio
Scrivi `perimetro` che riceve base e altezza e stampa il perimetro, e `conta_argomenti` che stampa quanti argomenti ha ricevuto.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "3x4" "$(perimetro 3 4)" "14"
eq "tre" "$(conta_argomenti a b c)" "3"
eq "nessuno" "$(conta_argomenti)" "0"
```

# Suggerimenti
1. `echo $(( 2 * ($1 + $2) ))`
2. `echo "$#"`

# Soluzione
```bash
perimetro() {
  echo $(( 2 * ($1 + $2) ))
}

conta_argomenti() {
  echo "$#"
}
```
