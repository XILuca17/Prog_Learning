---
title: "Sostituire: ${s//a/b}"
type: code
xp: 25
---

# Spiegazione
```bash
s="banana"
echo ${s/a/o}      # bonana (solo la prima)
echo ${s//a/o}     # bonono (tutte)
echo ${s//a/}      # bnn (le toglie)
```

# Esempio
```bash
frase="il gatto e il topo"
echo "${frase//il/un}"
```

# Esercizio
Scrivi `slug` che sostituisce tutti gli spazi con trattini (`il drago rosso` → `il-drago-rosso`) e `senza_vocali` che toglie tutte le `a`, `e`, `i`, `o`, `u`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "slug" "$(slug "il drago rosso")" "il-drago-rosso"
eq "vocali" "$(senza_vocali "pixel code")" "pxl cd"
```

# Suggerimenti
1. `${s// /-}` sostituisce gli spazi.
2. Una sostituzione per ogni vocale.

# Soluzione
```bash
slug() {
  local s=$1
  echo "${s// /-}"
}

senza_vocali() {
  local s=$1
  s=${s//a/}
  s=${s//e/}
  s=${s//i/}
  s=${s//o/}
  s=${s//u/}
  echo "$s"
}
```
