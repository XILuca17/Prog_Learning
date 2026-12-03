---
title: "Vero o falso: return"
type: code
xp: 25
---

# Spiegazione
In Bash una funzione non restituisce valori con `return`, ma un **codice di uscita**: `0` vuol dire **successo/vero**, qualunque altro numero **fallimento/falso**. Così la funzione si può usare direttamente in un `if`:

```bash
e_pari() {
  [ $(( $1 % 2 )) -eq 0 ]    # il risultato del test diventa il codice
}
if e_pari 4; then echo "pari"; fi
```

`$?` contiene il codice dell'ultimo comando.

# Esempio
```bash
grande() {
  if [ "$1" -gt 100 ]; then
    return 0
  fi
  return 1
}
if grande 500; then echo "sì"; fi
```

# Esercizio
Scrivi `e_primo` che **non stampa niente** ma restituisce 0 (vero) se il numero è primo e 1 (falso) altrimenti.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
check "7 è primo" e_primo 7
check "97 è primo" e_primo 97
check "91 non è primo" eval '! e_primo 91'
check "1 non è primo" eval '! e_primo 1'
eq "non stampa" "$(e_primo 7)" ""
```

# Suggerimenti
1. `return 1` appena trovi un divisore.
2. Alla fine `return 0`.

# Soluzione
```bash
e_primo() {
  local d=2
  if [ "$1" -lt 2 ]; then
    return 1
  fi
  while [ $(( d * d )) -le "$1" ]; do
    if [ $(( $1 % d )) -eq 0 ]; then
      return 1
    fi
    d=$(( d + 1 ))
  done
  return 0
}
```
