---
title: "Cartelle: mkdir, cp, mv, rm"
type: code
xp: 25
---

# Spiegazione
```bash
mkdir -p a/b/c       # crea anche le cartelle intermedie
cp file.txt copia.txt
mv vecchio.txt nuovo.txt     # sposta o rinomina
rm file.txt
ls cartella
```

Attenzione: `rm` cancella **per sempre**, senza cestino!

# Esempio
```bash
mkdir -p prova/dentro
touch prova/dentro/x.txt
ls prova/dentro
```

# Esercizio
Scrivi `archivia` che riceve una cartella e un nome di file: crea la sottocartella `archivio` dentro la cartella (se manca) e ci **sposta** il file.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
rm -rf scrivania
mkdir scrivania
echo dati > scrivania/vecchio.txt
archivia scrivania vecchio.txt
check "spostato" [ -f scrivania/archivio/vecchio.txt ]
check "non più qui" [ ! -e scrivania/vecchio.txt ]
eq "contenuto" "$(cat scrivania/archivio/vecchio.txt)" "dati"
```

# Suggerimenti
1. `mkdir -p "$1/archivio"`
2. `mv "$1/$2" "$1/archivio/"`

# Soluzione
```bash
archivia() {
  mkdir -p "$1/archivio"
  mv "$1/$2" "$1/archivio/"
}
```
