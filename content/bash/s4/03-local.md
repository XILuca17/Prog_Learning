---
title: "Variabili locali: local"
type: code
xp: 25
---

# Spiegazione
Normalmente le variabili di una funzione sono visibili **ovunque** e possono rovinare quelle di fuori! Con `local` restano dentro la funzione:

```bash
conta() {
  local i
  for i in 1 2 3; do :; done
}
i=100
conta
echo "$i"    # ancora 100
```

# Esempio
```bash
f() {
  local x=5
  echo "dentro $x"
}
x=1
f
echo "fuori $x"
```

# Esercizio
Scrivi `media` che stampa la media intera di tutti gli argomenti (0 se nessuno), usando solo variabili `local`: le variabili `t` e `n` di fuori non devono cambiare.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
t=999
n=888
media 2 4 9 > /dev/null
eq "t non cambia" "$t" "999"
eq "n non cambia" "$n" "888"
eq "media" "$(media 2 4 9)" "5"
eq "nessuno" "$(media)" "0"
```

# Suggerimenti
1. `local t=0` e `local n`.
2. Dividi per `$#`.

# Soluzione
```bash
media() {
  local t=0
  local n
  if [ "$#" -eq 0 ]; then
    echo 0
    return
  fi
  for n in "$@"; do
    t=$(( t + n ))
  done
  echo $(( t / $# ))
}
```
