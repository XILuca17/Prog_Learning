---
title: "Aggiungere: +="
type: code
xp: 25
---

# Spiegazione
```bash
zaino=()
zaino+=(spada)
zaino+=(mappa corda)
zaino[5]=scudo        # si può anche scrivere in una posizione
```

# Esempio
```bash
v=(1 2)
v+=(3)
echo "${v[@]}"
```

# Esercizio
Scrivi `unici` che stampa gli argomenti senza doppioni, nell'ordine in cui compaiono la prima volta.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "unici" "$(unici mappa corda mappa arco corda)" "mappa corda arco"
eq "tutti diversi" "$(unici a b)" "a b"
```

# Suggerimenti
1. Per ogni elemento, controlla se è già in `r`.
2. Aggiungi con `r+=("$x")`.

# Soluzione
```bash
unici() {
  local r=()
  local x
  local y
  local trovato
  for x in "$@"; do
    trovato=no
    for y in "${r[@]}"; do
      if [ "$x" = "$y" ]; then
        trovato=si
      fi
    done
    if [ "$trovato" = "no" ]; then
      r+=("$x")
    fi
  done
  echo "${r[*]}"
}
```
