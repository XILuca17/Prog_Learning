---
title: "Array"
type: code
xp: 25
---

# Spiegazione
Un **array** è una lista di valori, tra parentesi e separati da spazi. Gli indici partono da 0:

```bash
zaino=(spada mappa corda)
echo "${zaino[0]}"      # spada
echo "${#zaino[@]}"     # 3 (quanti sono)
echo "${zaino[@]}"      # tutti
```

# Esempio
```bash
voti=(7 9 6)
echo "${voti[1]} ${#voti[@]}"
```

# Esercizio
Scrivi `primo_e_quanti` che riceve degli argomenti, li mette in un array `local v=("$@")` e stampa il primo elemento e quanti sono, separati da uno spazio.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "tre" "$(primo_e_quanti spada mappa corda)" "spada 3"
eq "uno" "$(primo_e_quanti arco)" "arco 1"
```

# Suggerimenti
1. `local v=("$@")`
2. `"${v[0]} ${#v[@]}"`

# Soluzione
```bash
primo_e_quanti() {
  local v=("$@")
  echo "${v[0]} ${#v[@]}"
}
```
