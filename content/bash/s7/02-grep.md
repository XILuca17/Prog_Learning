---
title: "Cercare righe: grep"
type: code
xp: 25
---

# Spiegazione
`grep` stampa solo le righe che contengono un testo:

```bash
grep "drago" file.txt     # le righe con "drago"
grep -i "drago"           # ignora le maiuscole
grep -v "drago"           # le righe SENZA drago
grep -c "drago"           # quante righe
```

# Esempio
```bash
printf 'mela\npera\nmelone\n' | grep "mel"
```

# Esercizio
Scrivi `solo_errori` che legge dall'input delle righe di log e stampa solo quelle che contengono `ERRORE` (anche scritto in minuscolo), e `conta_errori` che ne stampa il numero.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
log=$(printf 'ok avvio\nERRORE disco\nok rete\nerrore memoria\n')
eq "righe" "$(solo_errori <<< "$log")" "$(printf 'ERRORE disco\nerrore memoria')"
eq "quante" "$(conta_errori <<< "$log")" "2"
```

# Suggerimenti
1. `grep -i "errore"` ignora le maiuscole.
2. `-c` conta le righe.

# Soluzione
```bash
solo_errori() {
  grep -i "errore"
}

conta_errori() {
  grep -ci "errore"
}
```
