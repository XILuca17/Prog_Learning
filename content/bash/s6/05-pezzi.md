---
title: "Pezzi di array e unset"
type: code
xp: 25
---

# Spiegazione
```bash
v=(a b c d e)
echo "${v[@]:1:3}"    # b c d (da 1, tre elementi)
echo "${v[@]: -2}"    # d e (gli ultimi 2: serve lo spazio!)
unset 'v[0]'          # toglie un elemento
```

# Esempio
```bash
v=(10 20 30 40)
echo "${v[@]:1:2}"
```

# Esercizio
Scrivi `coda_turno` che riceve dei nomi: stampa su una riga il primo (che "esce") e su una seconda riga gli altri separati da spazi.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "turno" "$(coda_turno Ada Bob Cid)" "$(printf 'Ada\nBob Cid')"
eq "uno solo" "$(coda_turno Ada)" "$(printf 'Ada\n')"
```

# Suggerimenti
1. Il primo è `${v[0]}`.
2. Gli altri: `${v[*]:1}`.

# Soluzione
```bash
coda_turno() {
  local v=("$@")
  echo "${v[0]}"
  echo "${v[*]:1}"
}
```
