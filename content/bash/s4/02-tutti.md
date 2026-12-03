---
title: "Tutti gli argomenti: "$@""
type: code
xp: 25
---

# Spiegazione
`"$@"` è la lista di **tutti** gli argomenti, ognuno separato: si scorre con `for`.

```bash
somma() {
  t=0
  for n in "$@"; do
    t=$(( t + n ))
  done
  echo "$t"
}
somma 1 2 3    # 6
```

# Esempio
```bash
elenca() {
  for x in "$@"; do
    echo "- $x"
  done
}
elenca spada mappa
```

# Esercizio
Scrivi `massimo` che stampa il più grande tra tutti gli argomenti.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "tre numeri" "$(massimo 3 9 2)" "9"
eq "uno solo" "$(massimo -4)" "-4"
eq "negativi" "$(massimo -5 -2 -9)" "-2"
```

# Suggerimenti
1. Parti da `m=$1`.
2. `for n in "$@"`

# Soluzione
```bash
massimo() {
  m=$1
  for n in "$@"; do
    if [ "$n" -gt "$m" ]; then
      m=$n
    fi
  done
  echo "$m"
}
```
