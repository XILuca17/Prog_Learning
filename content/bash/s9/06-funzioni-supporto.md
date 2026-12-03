---
title: "Mettere insieme"
type: code
xp: 25
---

# Spiegazione
Uno script ben fatto è diviso in piccole funzioni, ognuna con un compito, che si chiamano a vicenda. Per esempio una funzione di controllo e una che fa il lavoro:

```bash
e_numero() { [[ "$1" =~ ^-?[0-9]+$ ]]; }

doppio() {
  e_numero "$1" || return 1
  echo $(( $1 * 2 ))
}
```

# Esempio
```bash
e_vuoto() { [ -z "$1" ]; }
e_vuoto "" && echo "vuoto"
```

# Esercizio
Scrivi `e_numero` (vero se intero, anche negativo) e `somma_valide` che stampa la somma dei soli argomenti che sono numeri, ignorando gli altri, usando `e_numero`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
check "numero" e_numero 42
check "negativo" e_numero -7
check "non numero" eval '! e_numero ciao'
eq "somma" "$(somma_valide 3 ciao 4 -2 x)" "5"
```

# Suggerimenti
1. `e_numero` contiene solo il test `[[ ... =~ ... ]]`.
2. Nel ciclo, `if e_numero "$x"; then`.

# Soluzione
```bash
e_numero() {
  [[ "$1" =~ ^-?[0-9]+$ ]]
}

somma_valide() {
  local t=0
  local x
  for x in "$@"; do
    if e_numero "$x"; then
      t=$(( t + x ))
    fi
  done
  echo "$t"
}
```
