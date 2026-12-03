---
title: "Lunghezza e pezzi di testo"
type: code
xp: 25
---

# Spiegazione
```bash
s="pixel"
echo ${#s}        # 5 (la lunghezza)
echo ${s:0:3}     # pix (da 0, lunghi 3)
echo ${s:2}       # xel (da 2 alla fine)
```

# Esempio
```bash
n="Leonardo"
echo "${#n} ${n:0:1}"
```

# Esercizio
Scrivi `codice` che stampa le prime 3 lettere seguite dalle ultime 2 (`Leonardo` → `Leodo`).

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "Leonardo" "$(codice Leonardo)" "Leodo"
eq "Pixel" "$(codice Pixel)" "Pixel"
```

# Suggerimenti
1. Le prime 3: `${s:0:3}`.
2. Le ultime 2 partono da `${#s} - 2`.

# Soluzione
```bash
codice() {
  local s=$1
  echo "${s:0:3}${s:$(( ${#s} - 2 ))}"
}
```
