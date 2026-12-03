---
title: "Cercare file: find"
type: code
xp: 25
---

# Spiegazione
`find` cerca file anche dentro le sottocartelle:

```bash
find foto -name "*.jpg"           # tutti i .jpg dentro foto/
find . -type d                    # solo cartelle
find . -type f -name "*.txt"      # solo file .txt
```

# Esempio
```bash
mkdir -p giochi/vecchi
touch giochi/a.sav giochi/vecchi/b.sav
find giochi -name "*.sav" | sort
```

# Esercizio
Scrivi `trova_salvataggi` che riceve una cartella e stampa i percorsi di tutti i file `.sav` dentro (anche nelle sottocartelle), in ordine alfabetico.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
rm -rf avventura
mkdir -p avventura/capitolo1 avventura/capitolo2
touch avventura/inizio.sav avventura/capitolo1/drago.sav avventura/capitolo2/note.txt
eq "salvataggi" "$(trova_salvataggi avventura)" "$(printf 'avventura/capitolo1/drago.sav\navventura/inizio.sav')"
```

# Suggerimenti
1. `find "$1" -type f -name "*.sav"`
2. Ordina con `sort`.

# Soluzione
```bash
trova_salvataggi() {
  find "$1" -type f -name "*.sav" | sort
}
```
