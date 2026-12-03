---
title: "Combinare condizioni: && e ||"
type: code
xp: 25
---

# Spiegazione
Le condizioni si combinano con `&&` (e) e `||` (o). `!` le nega.

```bash
if [ "$eta" -ge 12 ] && [ "$biglietto" = "si" ]; then
  echo "entra"
fi
```

# Esempio
```bash
a=5
if [ "$a" -gt 0 ] && [ "$a" -lt 10 ]; then
  echo "una cifra"
fi
```

# Esercizio
Scrivi `puo_entrare` che riceve età e biglietto (`si`/`no`) e stampa `si` se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65; altrimenti `no`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "ragazzo con biglietto" "$(puo_entrare 14 si)" "si"
eq "ragazzo senza" "$(puo_entrare 14 no)" "no"
eq "bambino" "$(puo_entrare 8 si)" "no"
eq "anziano" "$(puo_entrare 70 no)" "si"
```

# Suggerimenti
1. Raggruppa con `{ ...; }`.
2. I testi si confrontano con `=`.

# Soluzione
```bash
puo_entrare() {
  if { [ "$1" -ge 12 ] && [ "$2" = "si" ]; } || [ "$1" -ge 65 ]; then
    echo "si"
  else
    echo "no"
  fi
}
```
