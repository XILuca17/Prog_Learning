---
title: "Gli indici: ${!v[@]}"
type: code
xp: 25
---

# Spiegazione
`${!v[@]}` è la lista degli **indici** dell'array: utile quando serve sapere la posizione.

```bash
v=(spada mappa)
for i in "${!v[@]}"; do
  echo "$i: ${v[$i]}"
done
```

# Esempio
```bash
v=(a b c)
for i in "${!v[@]}"; do
  echo "$(( i + 1 )). ${v[$i]}"
done
```

# Esercizio
Scrivi `posizione` che riceve un elemento da cercare seguito dalla lista, e stampa la posizione (da 0) della sua prima comparsa, oppure `-1`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "mappa" "$(posizione mappa spada mappa corda)" "1"
eq "primo" "$(posizione spada spada mappa)" "0"
eq "assente" "$(posizione arco spada)" "-1"
```

# Suggerimenti
1. `shift` toglie il primo argomento: poi `"$@"` è la lista.
2. `for i in "${!v[@]}"`

# Soluzione
```bash
posizione() {
  local cerca=$1
  shift
  local v=("$@")
  local i
  for i in "${!v[@]}"; do
    if [ "${v[$i]}" = "$cerca" ]; then
      echo "$i"
      return
    fi
  done
  echo -1
}
```
