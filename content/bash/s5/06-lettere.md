---
title: "Scorrere le lettere"
type: code
xp: 25
---

# Spiegazione
Per scorrere un testo lettera per lettera si usa un ciclo sugli indici:

```bash
s="ciao"
for (( i = 0; i < ${#s}; i++ )); do
  c=${s:i:1}
  echo "$c"
done
```

# Esempio
```bash
s="abc"
r=""
for (( i = 0; i < ${#s}; i++ )); do
  r="${s:i:1}$r"
done
echo "$r"
```

# Esercizio
Scrivi `somma_cifre` che stampa la somma di tutte le cifre presenti nel testo (`R2-D2` → 4).

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "R2-D2" "$(somma_cifre R2-D2)" "4"
eq "data" "$(somma_cifre 3/12)" "6"
eq "nessuna" "$(somma_cifre ciao)" "0"
```

# Suggerimenti
1. `c=${s:i:1}` è la lettera in posizione i.
2. Controlla se è una cifra con `[[ "$c" =~ [0-9] ]]`.

# Soluzione
```bash
somma_cifre() {
  local s=$1
  local t=0
  local i
  local c
  for (( i = 0; i < ${#s}; i++ )); do
    c=${s:i:1}
    if [[ "$c" =~ [0-9] ]]; then
      t=$(( t + c ))
    fi
  done
  echo "$t"
}
```
