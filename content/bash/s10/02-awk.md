---
title: "Colonne e conti: awk"
type: code
xp: 25
---

# Spiegazione
`awk` divide ogni riga in **campi** (`$1`, `$2`…, separati da spazi o dal separatore dato con `-F`) e può fare conti:

```bash
echo "Ada 9" | awk '{print $1}'                   # Ada
awk -F',' '{print $2}'                            # seconda colonna di un CSV
awk '{s += $2} END {print s}'                     # somma della colonna 2
awk '$2 > 5 {print $1}'                           # solo se la colonna 2 è > 5
```

# Esempio
```bash
printf 'Ada 9\nBob 5\n' | awk '{s += $2} END {print s}'
```

# Esercizio
Scrivi `promossi` che legge righe `nome voto` e stampa i nomi con voto almeno 6, uno per riga, e `media_voti` che stampa la media dei voti (intera) usando `awk`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
v=$(printf 'Ada 9\nBob 5\nCid 6\n')
eq "promossi" "$(promossi <<< "$v")" "$(printf 'Ada\nCid')"
eq "media" "$(media_voti <<< "$v")" "6"
```

# Suggerimenti
1. `awk '$2 >= 6 {print $1}'`
2. Nell'`END` dividi la somma per il numero di righe.

# Soluzione
```bash
promossi() {
  awk '$2 >= 6 {print $1}'
}

media_voti() {
  awk '{s += $2; n++} END {if (n > 0) print int(s / n); else print 0}'
}
```
