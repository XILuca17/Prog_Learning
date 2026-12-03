---
title: "Boss: il Re della shell"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss usa tutti gli strumenti.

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
Scrivi `importa` che legge righe CSV `nome,classe,punti` dall'input, salta l'intestazione (la prima riga, con `tail -n +2`) e le righe vuote, e stampa le righe rimaste.

# Test 1
```bash
csv=$(printf 'nome,classe,punti\nAda,maga,9\n\nBob,guerriero,5\nCid,mago,7\n')
eq "importa" "$(importa <<< "$csv")" "$(printf 'Ada,maga,9\nBob,guerriero,5\nCid,mago,7')"
```

# Suggerimenti 1
1. `tail -n +2` parte dalla seconda riga.
2. `grep -v '^$'` toglie le vuote.

# Fase 2
Aggiungi `punti_per_classe` che legge le righe importate e stampa, per ogni classe in ordine alfabetico, `classe totale`.

# Test 2
```bash
righe=$(printf 'Ada,maga,9\nBob,guerriero,5\nCid,maga,7\n')
eq "per classe" "$(punti_per_classe <<< "$righe")" "$(printf 'guerriero 5\nmaga 16')"
```

# Suggerimenti 2
1. `awk -F',' '{s[$2] += $3} END {for (c in s) print c, s[c]}'`
2. Poi `sort`.

# Fase 3
Aggiungi `campione` che legge le righe importate e stampa `NOME (CLASSE) con PUNTI punti` per chi ha più punti.

# Test 3
```bash
righe=$(printf 'Ada,maga,9\nBob,guerriero,5\nCid,mago,12\n')
eq "campione" "$(campione <<< "$righe")" "Cid (mago) con 12 punti"
```

# Suggerimenti 3
1. `sort -t',' -k3,3nr | head -n 1`
2. Poi `awk -F',' '{print $1 " (" $2 ") con " $3 " punti"}'`.

# Suggerimenti
1. `tail -n +2` parte dalla seconda riga.
2. `grep -v '^$'` toglie le vuote.

# Soluzione
```bash
importa() {
  tail -n +2 | grep -v '^$'
}

punti_per_classe() {
  awk -F',' '{s[$2] += $3} END {for (c in s) print c, s[c]}' | sort
}

campione() {
  sort -t',' -k3,3nr | head -n 1 | awk -F',' '{print $1 " (" $2 ") con " $3 " punti"}'
}
```
