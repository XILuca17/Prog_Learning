---
title: "Leggere un file"
type: code
xp: 25
---

# Spiegazione
Un file si può passare come input a un comando o a un ciclo con `<`:

```bash
wc -l < note.txt
while read -r riga; do
  echo "> $riga"
done < note.txt
```

# Esempio
```bash
printf 'a\nb\n' > lettere.txt
while read -r r; do echo "-$r-"; done < lettere.txt
```

# Esercizio
Scrivi `numera` che riceve un nome di file e ne stampa le righe numerate così: `1: prima`, `2: seconda`…

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
printf 'spada\nmappa\n' > zaino.txt
eq "numerate" "$(numera zaino.txt)" "$(printf '1: spada\n2: mappa')"
```

# Suggerimenti
1. `while read -r riga; do ... done < "$1"`
2. Un contatore `n`.

# Soluzione
```bash
numera() {
  local n=0
  local riga
  while read -r riga; do
    n=$(( n + 1 ))
    echo "$n: $riga"
  done < "$1"
}
```
