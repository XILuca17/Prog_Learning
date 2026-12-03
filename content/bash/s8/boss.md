---
title: "Boss: il custode dell'archivio"
type: boss
xp: 120
---

# Spiegazione
Il custode tiene in ordine i file del regno.

# Esempio
```bash
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```bash
# scrivi qui le funzioni
```

# Fase 1
Scrivi `salva_punti` che riceve un file, un nome e dei punti e aggiunge la riga `nome,punti`.

# Test 1
```bash
rm -f classifica.csv
salva_punti classifica.csv Ada 9
salva_punti classifica.csv Bob 5
eq "file" "$(cat classifica.csv)" "$(printf 'Ada,9\nBob,5')"
```

# Suggerimenti 1
1. `echo "$2,$3" >> "$1"`
2. Aggiungi, non sostituire.

# Fase 2
Aggiungi `migliore` che riceve il file e stampa il nome con più punti.

# Test 2
```bash
printf 'Ada,9\nBob,5\nCid,12\n' > classifica.csv
eq "migliore" "$(migliore classifica.csv)" "Cid"
```

# Suggerimenti 2
1. `sort -t',' -k2 -nr "$1" | head -n 1`
2. Poi `cut -d',' -f1`.

# Fase 3
Aggiungi `totale_punti` che riceve il file e stampa la somma dei punti (0 se il file non esiste).

# Test 3
```bash
printf 'Ada,9\nBob,5\n' > classifica.csv
eq "totale" "$(totale_punti classifica.csv)" "14"
rm -f niente.csv
eq "assente" "$(totale_punti niente.csv)" "0"
```

# Suggerimenti 3
1. Controlla prima con `[ -f "$1" ]`.
2. `while IFS=',' read -r n p; do ... done < "$1"`

# Suggerimenti
1. `echo "$2,$3" >> "$1"`
2. Aggiungi, non sostituire.

# Soluzione
```bash
salva_punti() {
  echo "$2,$3" >> "$1"
}

migliore() {
  sort -t',' -k2 -nr "$1" | head -n 1 | cut -d',' -f1
}

totale_punti() {
  local t=0
  local n
  local p
  if [ ! -f "$1" ]; then
    echo 0
    return
  fi
  while IFS=',' read -r n p; do
    t=$(( t + p ))
  done < "$1"
  echo "$t"
}
```
