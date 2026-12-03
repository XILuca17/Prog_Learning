---
title: "Confrontare testi"
type: code
xp: 25
---

# Spiegazione
Per i testi si usa `[[ ]]`, più comodo:

```bash
[[ "$a" == "$b" ]]      # uguali
[[ "$a" != "$b" ]]      # diversi
[[ -z "$s" ]]           # vuoto
[[ -n "$s" ]]           # non vuoto
[[ "$f" == *.txt ]]     # finisce con .txt (un "modello")
```

# Esempio
```bash
file="foto.png"
if [[ "$file" == *.png ]]; then
  echo "immagine"
fi
```

# Esercizio
Scrivi `tipo_file` che riceve un nome di file e stampa `immagine` (se finisce con `.png` o `.jpg`), `testo` (se finisce con `.txt`), `vuoto` (se il nome è vuoto), altrimenti `altro`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "png" "$(tipo_file gatto.png)" "immagine"
eq "jpg" "$(tipo_file mare.jpg)" "immagine"
eq "txt" "$(tipo_file note.txt)" "testo"
eq "vuoto" "$(tipo_file "")" "vuoto"
eq "altro" "$(tipo_file script.sh)" "altro"
```

# Suggerimenti
1. `[[ -z "$1" ]]` per il vuoto.
2. `[[ "$1" == *.png || "$1" == *.jpg ]]`

# Soluzione
```bash
tipo_file() {
  if [[ -z "$1" ]]; then
    echo "vuoto"
  elif [[ "$1" == *.png || "$1" == *.jpg ]]; then
    echo "immagine"
  elif [[ "$1" == *.txt ]]; then
    echo "testo"
  else
    echo "altro"
  fi
}
```
