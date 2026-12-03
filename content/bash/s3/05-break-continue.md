---
title: "break e continue"
type: code
xp: 25
---

# Spiegazione
- `break` esce dal ciclo
- `continue` salta al giro dopo

# Esempio
```bash
for i in {1..10}; do
  if [ $(( i % 2 )) -eq 0 ]; then continue; fi
  if [ "$i" -gt 7 ]; then break; fi
  echo "$i"
done
```

# Esercizio
Scrivi `primo_divisore` che stampa il più piccolo divisore di n maggiore di 1 (per un primo è n). Usa `break`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "91" "$(primo_divisore 91)" "7"
eq "primo" "$(primo_divisore 13)" "13"
eq "pari" "$(primo_divisore 100)" "2"
```

# Suggerimenti
1. Parti da `d=2`.
2. Appena `$1 % d` è 0, `break`.

# Soluzione
```bash
primo_divisore() {
  d=2
  while [ "$d" -lt "$1" ]; do
    if [ $(( $1 % d )) -eq 0 ]; then
      break
    fi
    d=$(( d + 1 ))
  done
  echo "$d"
}
```
