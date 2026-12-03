---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le regole.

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
Scrivi `pedaggio` che riceve l'età e stampa 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.

# Test 1
```bash
eq "bambino" "$(pedaggio 6)" "0"
eq "adulto" "$(pedaggio 30)" "5"
eq "10 anni" "$(pedaggio 10)" "5"
eq "anziano" "$(pedaggio 70)" "2"
```

# Suggerimenti 1
1. Una catena `if` / `elif` / `else`.
2. Attenzione ai confini.

# Fase 2
Aggiungi `puo_passare` che riceve età e monete e stampa `si` o `no`.

# Test 2
```bash
eq "bastano" "$(puo_passare 30 5)" "si"
eq "non bastano" "$(puo_passare 30 4)" "no"
```

# Suggerimenti 2
1. `p=$(pedaggio "$1")`
2. `[ "$2" -ge "$p" ]`

# Fase 3
Aggiungi `messaggio` che stampa `Passa pure` oppure `Ti mancano N monete`.

# Test 3
```bash
eq "passa" "$(messaggio 30 9)" "Passa pure"
eq "mancano" "$(messaggio 30 2)" "Ti mancano 3 monete"
```

# Suggerimenti 3
1. Riusa `puo_passare` e `pedaggio`.
2. `[ "$(puo_passare "$1" "$2")" = "si" ]`

# Suggerimenti
1. Una catena `if` / `elif` / `else`.
2. Attenzione ai confini.

# Soluzione
```bash
pedaggio() {
  if [ "$1" -lt 10 ]; then
    echo 0
  elif [ "$1" -ge 65 ]; then
    echo 2
  else
    echo 5
  fi
}

puo_passare() {
  p=$(pedaggio "$1")
  if [ "$2" -ge "$p" ]; then
    echo "si"
  else
    echo "no"
  fi
}

messaggio() {
  if [ "$(puo_passare "$1" "$2")" = "si" ]; then
    echo "Passa pure"
  else
    echo "Ti mancano $(( $(pedaggio "$1") - $2 )) monete"
  fi
}
```
