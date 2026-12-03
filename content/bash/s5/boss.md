---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene.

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
Scrivi `rovescia` che stampa il testo al contrario.

# Test 1
```bash
eq "pixel" "$(rovescia pixel)" "lexip"
eq "vuoto" "$(rovescia "")" ""
```

# Suggerimenti 1
1. Scorri le lettere.
2. Metti ogni lettera **davanti**: `r="$c$r"`.

# Fase 2
Aggiungi `palindroma` che stampa `si` o `no` (ignora spazi e maiuscole).

# Test 2
```bash
eq "Anna" "$(palindroma Anna)" "si"
eq "frase" "$(palindroma "I topi non avevano nipoti")" "si"
eq "no" "$(palindroma pixel)" "no"
```

# Suggerimenti 2
1. Togli gli spazi con `${s// /}` e porta in minuscolo con `tr`.
2. Confronta con `$(rovescia "$p")`.

# Fase 3
Aggiungi `acronimo` che stampa le iniziali maiuscole delle parole.

# Test 3
```bash
eq "PNG" "$(acronimo "portable network graphics")" "PNG"
eq "spazi" "$(acronimo "ciao  mondo")" "CM"
```

# Suggerimenti 3
1. `for p in $1` (senza virgolette!) spezza sugli spazi.
2. Prendi `${p:0:1}` e alla fine usa `tr`.

# Suggerimenti
1. Scorri le lettere.
2. Metti ogni lettera **davanti**: `r="$c$r"`.

# Soluzione
```bash
rovescia() {
  local s=$1
  local r=""
  local i
  for (( i = 0; i < ${#s}; i++ )); do
    r="${s:i:1}$r"
  done
  echo "$r"
}

palindroma() {
  local p
  p=$(echo "${1// /}" | tr 'A-Z' 'a-z')
  if [ "$p" = "$(rovescia "$p")" ]; then
    echo "si"
  else
    echo "no"
  fi
}

acronimo() {
  local r=""
  local p
  for p in $1; do
    r="$r${p:0:1}"
  done
  echo "$r" | tr 'a-z' 'A-Z'
}
```
