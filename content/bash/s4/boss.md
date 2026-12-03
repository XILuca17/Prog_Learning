---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per funzioni.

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
Scrivi `in_fahrenheit` che converte gradi Celsius in Fahrenheit (conti interi: `c * 9 / 5 + 32`).

# Test 1
```bash
eq "100" "$(in_fahrenheit 100)" "212"
eq "0" "$(in_fahrenheit 0)" "32"
```

# Suggerimenti 1
1. `echo $(( $1 * 9 / 5 + 32 ))`
2. Moltiplica prima di dividere.

# Fase 2
Aggiungi `somma_tutti` che stampa la somma di tutti gli argomenti (0 se nessuno).

# Test 2
```bash
eq "tre" "$(somma_tutti 1 2 6)" "9"
eq "nessuno" "$(somma_tutti)" "0"
```

# Suggerimenti 2
1. `for n in "$@"`
2. Usa variabili `local`.

# Fase 3
Aggiungi `e_quadrato` che restituisce vero (0) se il numero è un quadrato perfetto, senza stampare nulla.

# Test 3
```bash
check "16" e_quadrato 16
check "1" e_quadrato 1
check "15 no" eval '! e_quadrato 15'
```

# Suggerimenti 3
1. Prova `i` da 0 finché `i * i <= n`.
2. Se `i * i` è uguale a n, `return 0`.

# Suggerimenti
1. `echo $(( $1 * 9 / 5 + 32 ))`
2. Moltiplica prima di dividere.

# Soluzione
```bash
in_fahrenheit() {
  echo $(( $1 * 9 / 5 + 32 ))
}

somma_tutti() {
  local t=0
  local n
  for n in "$@"; do
    t=$(( t + n ))
  done
  echo "$t"
}

e_quadrato() {
  local i=0
  while [ $(( i * i )) -le "$1" ]; do
    if [ $(( i * i )) -eq "$1" ]; then
      return 0
    fi
    i=$(( i + 1 ))
  done
  return 1
}
```
