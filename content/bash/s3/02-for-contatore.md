---
title: "for con contatore"
type: code
xp: 25
---

# Spiegazione
Quando i limiti sono variabili si usa il `for` "alla C", con le doppie parentesi:

```bash
totale=0
for (( i = 1; i <= n; i++ )); do
  totale=$(( totale + i ))
done
```

(`{1..$n}` **non** funziona con le variabili!)

# Esempio
```bash
n=4
for (( i = n; i >= 1; i-- )); do
  echo "$i"
done
```

# Esercizio
Scrivi `somma_pari` che riceve n e stampa la somma dei pari da 2 a n.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "fino a 10" "$(somma_pari 10)" "30"
eq "fino a 7" "$(somma_pari 7)" "12"
eq "fino a 1" "$(somma_pari 1)" "0"
```

# Suggerimenti
1. `for (( i = 2; i <= $1; i += 2 ))`
2. Alla fine `echo "$totale"`.

# Soluzione
```bash
somma_pari() {
  totale=0
  for (( i = 2; i <= $1; i += 2 )); do
    totale=$(( totale + i ))
  done
  echo "$totale"
}
```
