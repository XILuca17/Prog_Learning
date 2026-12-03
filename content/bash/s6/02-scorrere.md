---
title: "Scorrere un array"
type: code
xp: 25
---

# Spiegazione
```bash
for o in "${zaino[@]}"; do
  echo "- $o"
done
```

Le virgolette attorno a `"${zaino[@]}"` tengono insieme gli elementi con spazi.

# Esempio
```bash
nomi=("Ada Lovelace" "Alan Turing")
for n in "${nomi[@]}"; do
  echo "$n"
done
```

# Esercizio
Scrivi `pari` che stampa, separati da spazi, solo gli argomenti pari.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "pari" "$(pari 1 2 3 4 6)" "2 4 6"
eq "nessuno" "$(pari 1 3)" ""
```

# Suggerimenti
1. Raccogli in un array `r`.
2. `"${r[*]}"` unisce con gli spazi.

# Soluzione
```bash
pari() {
  local r=()
  local n
  for n in "$@"; do
    if [ $(( n % 2 )) -eq 0 ]; then
      r+=("$n")
    fi
  done
  echo "${r[*]}"
}
```
