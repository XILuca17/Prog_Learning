---
title: "Maiuscole e minuscole: tr"
type: code
xp: 25
---

# Spiegazione
Per cambiare maiuscole e minuscole si usa il comando `tr` (*translate*), che legge il testo da una **pipe** `|`:

```bash
echo "Ciao" | tr 'a-z' 'A-Z'    # CIAO
echo "Ciao" | tr 'A-Z' 'a-z'    # ciao
echo "a-b-c" | tr '-' ' '       # a b c
echo "banana" | tr -d 'a'       # bnn (cancella)
```

# Esempio
```bash
echo "PixelCode" | tr 'A-Z' 'a-z'
```

# Esercizio
Scrivi `stessa_parola` che riceve due parole e stampa `si` se sono uguali ignorando le maiuscole, altrimenti `no`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "maiuscole" "$(stessa_parola Drago DRAGO)" "si"
eq "uguali" "$(stessa_parola elfo elfo)" "si"
eq "diverse" "$(stessa_parola orco orchi)" "no"
```

# Suggerimenti
1. `a=$(echo "$1" | tr 'A-Z' 'a-z')`
2. Poi confronta con `=`.

# Soluzione
```bash
stessa_parola() {
  local a
  local b
  a=$(echo "$1" | tr 'A-Z' 'a-z')
  b=$(echo "$2" | tr 'A-Z' 'a-z')
  if [ "$a" = "$b" ]; then
    echo "si"
  else
    echo "no"
  fi
}
```
