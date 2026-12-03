---
title: "Tanti file: i caratteri jolly"
type: code
xp: 25
---

# Spiegazione
`*` sta per "qualsiasi testo": `*.txt` diventa la lista di tutti i file che finiscono con `.txt` nella cartella.

```bash
for f in *.txt; do
  echo "trovato $f"
done
```

Se non c'è nessun file, il modello resta scritto così com'è: conviene controllare con `[ -e "$f" ]`.

# Esempio
```bash
touch a.log b.log
for f in *.log; do echo "$f"; done
```

# Esercizio
Scrivi `conta_estensione` che riceve una cartella e un'estensione e stampa quanti file con quell'estensione ci sono nella cartella.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
rm -rf bottino
mkdir bottino
touch bottino/a.png bottino/b.png bottino/c.txt
eq "png" "$(conta_estensione bottino png)" "2"
eq "txt" "$(conta_estensione bottino txt)" "1"
eq "nessuno" "$(conta_estensione bottino jpg)" "0"
```

# Suggerimenti
1. `for f in "$1"/*."$2"`
2. Conta solo se `[ -e "$f" ]`.

# Soluzione
```bash
conta_estensione() {
  local n=0
  local f
  for f in "$1"/*."$2"; do
    if [ -e "$f" ]; then
      n=$(( n + 1 ))
    fi
  done
  echo "$n"
}
```
