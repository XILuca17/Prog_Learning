---
title: "Togliere inizio e fine: # e %"
type: code
xp: 25
---

# Spiegazione
Molto utile con i nomi di file:

```bash
f="foto/vacanze/mare.jpg"
echo ${f##*/}     # mare.jpg   (toglie tutto fino all'ultimo /)
echo ${f%/*}      # foto/vacanze  (toglie dall'ultimo / in poi)
echo ${f%.jpg}    # foto/vacanze/mare
echo ${f##*.}     # jpg        (l'estensione)
```

`#` toglie dall'inizio, `%` dalla fine; raddoppiati (`##`, `%%`) tolgono il più possibile.

# Esempio
```bash
f="documenti/lettera.txt"
echo "${f##*/} ${f##*.}"
```

# Esercizio
Scrivi `nome_file` (solo il nome finale, senza cartelle), `estensione` e `cambia_estensione` che riceve un percorso e una nuova estensione (`cambia_estensione a/foto.png jpg` → `a/foto.jpg`).

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "nome" "$(nome_file foto/vacanze/mare.jpg)" "mare.jpg"
eq "estensione" "$(estensione foto/mare.jpg)" "jpg"
eq "cambia" "$(cambia_estensione a/foto.png jpg)" "a/foto.jpg"
```

# Suggerimenti
1. `${1##*/}` e `${1##*.}`
2. `${1%.*}` toglie l'estensione.

# Soluzione
```bash
nome_file() {
  echo "${1##*/}"
}

estensione() {
  echo "${1##*.}"
}

cambia_estensione() {
  echo "${1%.*}.$2"
}
```
