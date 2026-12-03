---
title: "Da righe ad argomenti: xargs"
type: code
xp: 25
---

# Spiegazione
`xargs` prende le righe che riceve e le passa come **argomenti** a un comando:

```bash
find . -name "*.tmp" | xargs rm            # cancella i file trovati
echo "a b c" | xargs -n 1 echo "-"         # un argomento per volta
```

# Esempio
```bash
printf '1\n2\n3\n' | xargs echo "numeri:"
```

# Esercizio
Scrivi `righe_totali` che riceve una cartella e stampa il numero totale di righe di tutti i file `.txt` che contiene (usa `find`, `xargs cat` e `wc -l`, e togli gli spazi).

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
rm -rf libri
mkdir -p libri/saghe
printf 'a\nb\n' > libri/uno.txt
printf 'c\nd\ne\n' > libri/saghe/due.txt
echo "x" > libri/note.md
eq "righe" "$(righe_totali libri)" "5"
```

# Suggerimenti
1. `find "$1" -type f -name "*.txt" | xargs cat`
2. Poi `wc -l | tr -d ' '`.

# Soluzione
```bash
righe_totali() {
  find "$1" -type f -name "*.txt" | xargs cat | wc -l | tr -d ' '
}
```
