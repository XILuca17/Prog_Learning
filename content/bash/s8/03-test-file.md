---
title: "Controllare i file"
type: code
xp: 25
---

# Spiegazione
```bash
[ -f note.txt ]     # esiste ed è un file
[ -d foto ]         # esiste ed è una cartella
[ -e qualcosa ]     # esiste
[ -s note.txt ]     # esiste e non è vuoto
```

# Esempio
```bash
touch vuoto.txt
if [ -f vuoto.txt ] && [ ! -s vuoto.txt ]; then echo "file vuoto"; fi
```

# Esercizio
Scrivi `descrivi` che riceve un percorso e stampa `cartella`, `file vuoto`, `file` oppure `non esiste`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
mkdir -p scrigno
: > vuoto.txt
echo x > pieno.txt
rm -f fantasma.txt
eq "cartella" "$(descrivi scrigno)" "cartella"
eq "vuoto" "$(descrivi vuoto.txt)" "file vuoto"
eq "pieno" "$(descrivi pieno.txt)" "file"
eq "assente" "$(descrivi fantasma.txt)" "non esiste"
```

# Suggerimenti
1. Controlla prima `-d`.
2. `[ ! -s "$1" ]` vuol dire "è vuoto".

# Soluzione
```bash
descrivi() {
  if [ -d "$1" ]; then
    echo "cartella"
  elif [ -f "$1" ] && [ ! -s "$1" ]; then
    echo "file vuoto"
  elif [ -f "$1" ]; then
    echo "file"
  else
    echo "non esiste"
  fi
}
```
