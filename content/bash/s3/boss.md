---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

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
Scrivi `fattoriale` che stampa n!.

# Test 1
```bash
eq "5!" "$(fattoriale 5)" "120"
eq "0!" "$(fattoriale 0)" "1"
eq "15!" "$(fattoriale 15)" "1307674368000"
```

# Suggerimenti 1
1. Accumulatore `r=1`.
2. `for (( i = 2; i <= $1; i++ ))`

# Fase 2
Aggiungi `scale` che riceve i piani e stampa quante scale servono se ognuna sale 3 piani (con `while`).

# Test 2
```bash
eq "10 piani" "$(scale 10)" "4"
eq "9 piani" "$(scale 9)" "3"
eq "0" "$(scale 0)" "0"
```

# Suggerimenti 2
1. Due contatori.
2. `while [ "$saliti" -lt "$1" ]`

# Fase 3
Aggiungi `primo` che stampa `si` se n è primo, altrimenti `no`.

# Test 3
```bash
eq "2" "$(primo 2)" "si"
eq "97" "$(primo 97)" "si"
eq "91" "$(primo 91)" "no"
eq "1" "$(primo 1)" "no"
```

# Suggerimenti 3
1. Minori di 2: `no`.
2. Prova i divisori finché `d * d <= n`.

# Suggerimenti
1. Accumulatore `r=1`.
2. `for (( i = 2; i <= $1; i++ ))`

# Soluzione
```bash
fattoriale() {
  r=1
  for (( i = 2; i <= $1; i++ )); do
    r=$(( r * i ))
  done
  echo "$r"
}

scale() {
  saliti=0
  n=0
  while [ "$saliti" -lt "$1" ]; do
    saliti=$(( saliti + 3 ))
    n=$(( n + 1 ))
  done
  echo "$n"
}

primo() {
  if [ "$1" -lt 2 ]; then
    echo "no"
    return
  fi
  d=2
  while [ $(( d * d )) -le "$1" ]; do
    if [ $(( $1 % d )) -eq 0 ]; then
      echo "no"
      return
    fi
    d=$(( d + 1 ))
  done
  echo "si"
}
```
