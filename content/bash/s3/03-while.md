---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
```bash
n=1
while [ "$n" -lt 100 ]; do
  n=$(( n * 2 ))
done
```

# Esempio
```bash
vite=3
while [ "$vite" -gt 0 ]; do
  echo "$vite"
  vite=$(( vite - 1 ))
done
```

# Esercizio
Scrivi `cifre` che riceve un numero e stampa di quante cifre è composto, dividendo per 10 in un `while` (per 0 stampa 1).

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "2024" "$(cifre 2024)" "4"
eq "7" "$(cifre 7)" "1"
eq "0" "$(cifre 0)" "1"
eq "100000" "$(cifre 100000)" "6"
```

# Suggerimenti
1. Parti da `c=1`.
2. Finché `n` è almeno 10, dividi e conta.

# Soluzione
```bash
cifre() {
  n=$1
  c=1
  while [ "$n" -ge 10 ]; do
    n=$(( n / 10 ))
    c=$(( c + 1 ))
  done
  echo "$c"
}
```
