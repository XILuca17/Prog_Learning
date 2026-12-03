---
title: "Ordinare per colonna"
type: code
xp: 25
---

# Spiegazione
`sort` può ordinare per una colonna precisa:

```bash
sort -t',' -k2 -n          # per la colonna 2, come numeri (-t è il separatore)
sort -t',' -k2,2nr -k1,1   # colonna 2 decrescente, a parità colonna 1
```

# Esempio
```bash
printf 'Bob,5\nAda,9\nCid,7\n' | sort -t',' -k2 -nr
```

# Esercizio
Scrivi `classifica` che legge righe `nome,punti` e stampa solo i nomi, per punti decrescenti e, a parità, in ordine alfabetico.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "classifica" "$(printf 'Bob,5\nZoe,9\nAda,9\n' | classifica)" "$(printf 'Ada\nZoe\nBob')"
```

# Suggerimenti
1. `sort -t',' -k2,2nr -k1,1`
2. Poi `cut -d',' -f1`.

# Soluzione
```bash
classifica() {
  sort -t',' -k2,2nr -k1,1 | cut -d',' -f1
}
```
