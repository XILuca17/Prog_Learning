---
title: "Boss: l'analista dei registri"
type: boss
xp: 120
---

# Spiegazione
L'analista legge registri di gioco.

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
Scrivi `vittorie` che legge righe `giocatore,esito` (esito `vinto` o `perso`) e stampa quante righe sono `vinto`.

# Test 1
```bash
r=$(printf 'Ada,vinto\nBob,perso\nAda,vinto\nCid,vinto\n')
eq "vittorie" "$(vittorie <<< "$r")" "3"
```

# Suggerimenti 1
1. `grep -c ",vinto"`
2. Oppure un ciclo `while read`.

# Fase 2
Aggiungi `giocatori` che stampa i nomi dei giocatori senza doppioni, in ordine alfabetico, uno per riga.

# Test 2
```bash
r=$(printf 'Bob,perso\nAda,vinto\nBob,vinto\n')
eq "giocatori" "$(giocatori <<< "$r")" "$(printf 'Ada\nBob')"
```

# Suggerimenti 2
1. `cut -d',' -f1`
2. Poi `sort -u`.

# Fase 3
Aggiungi `campione` che stampa il giocatore con più vittorie.

# Test 3
```bash
r=$(printf 'Ada,vinto\nBob,vinto\nBob,vinto\nAda,perso\n')
eq "campione" "$(campione <<< "$r")" "Bob"
```

# Suggerimenti 3
1. Tieni solo le vittorie con `grep`.
2. Poi nomi, `sort | uniq -c | sort -nr | head -n 1`.

# Suggerimenti
1. `grep -c ",vinto"`
2. Oppure un ciclo `while read`.

# Soluzione
```bash
vittorie() {
  grep -c ",vinto"
}

giocatori() {
  cut -d',' -f1 | sort -u
}

campione() {
  grep ",vinto" | cut -d',' -f1 | sort | uniq -c | sort -k1,1nr -k2,2 | head -n 1 | awk '{print $2}'
}
```
