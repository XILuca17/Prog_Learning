---
title: Funzioni e argomenti
type: order
xp: 30
---

# Spiegazione
Una funzione Bash si definisce così e si chiama come un comando:

```bash
saluta() {
  echo "Ciao $1, hai $2 anni"
}
saluta Ada 36
```

- `$1`, `$2`… sono gli **argomenti**; `$#` è quanti sono; `"$@"` sono tutti
- `local` crea una variabile visibile solo dentro la funzione
- il "risultato" di una funzione di solito è ciò che **stampa**: si cattura con `$( ... )`

# Esempio
```bash
quadrato() {
  local n=$1
  echo $(( n * n ))
}
risultato=$(quadrato 7)
echo "Il quadrato è $risultato"
```

# Esercizio
Riordina le righe della funzione `massimo`, che stampa il più grande tra tutti i numeri ricevuti come argomenti.

# Codice
```bash
massimo() {
  local max=$1
  for n in "$@"; do
    if [ "$n" -gt "$max" ]; then
      max=$n
    fi
  done
  echo "$max"
}
```

# Test
```bash
eq "3 9 2" "$(massimo 3 9 2)" "9"
eq "un numero" "$(massimo 5)" "5"
eq "negativi" "$(massimo -4 -1 -7)" "-1"
```

# Suggerimenti
1. Si parte dal primo argomento `$1` come massimo provvisorio.
2. Il ciclo `for` contiene un `if`; il `fi` chiude l'if e il `done` chiude il ciclo.
3. Alla fine si stampa il massimo, poi la `}` chiude la funzione.

# Soluzione
```bash
massimo() {
  local max=$1
  for n in "$@"; do
    if [ "$n" -gt "$max" ]; then
      max=$n
    fi
  done
  echo "$max"
}
```
