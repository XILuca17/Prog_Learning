---
title: "Confrontare numeri"
type: code
xp: 25
---

# Spiegazione
I confronti tra numeri si scrivono dentro `[ ]` (con gli spazi!) usando delle sigle:

| sigla | significa |
|---|---|
| `-eq` | uguale |
| `-ne` | diverso |
| `-lt` / `-le` | minore / minore o uguale |
| `-gt` / `-ge` | maggiore / maggiore o uguale |

```bash
if [ "$vite" -eq 0 ]; then
  echo "sconfitto"
fi
```

# Esempio
```bash
n=5
if [ "$n" -gt 3 ]; then
  echo "grande"
fi
```

# Esercizio
Scrivi `sconfitto` che riceve le vite e stampa `si` se sono 0 o meno, altrimenti `no`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "0 vite" "$(sconfitto 0)" "si"
eq "3 vite" "$(sconfitto 3)" "no"
eq "-1" "$(sconfitto -1)" "si"
```

# Suggerimenti
1. `if [ "$1" -le 0 ]; then`
2. Chiudi con `fi`.

# Soluzione
```bash
sconfitto() {
  if [ "$1" -le 0 ]; then
    echo "si"
  else
    echo "no"
  fi
}
```
