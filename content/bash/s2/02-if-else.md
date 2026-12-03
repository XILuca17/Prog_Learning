---
title: "Se... altrimenti"
type: code
xp: 25
---

# Spiegazione
```bash
if [ "$punti" -ge 100 ]; then
  echo "superato"
else
  echo "riprova"
fi
```

`then` apre il ramo, `else` l'alternativa, `fi` (cioè `if` al contrario) chiude.

# Esempio
```bash
eta=15
if [ "$eta" -ge 18 ]; then
  echo "maggiorenne"
else
  echo "minorenne"
fi
```

# Esercizio
Scrivi `pari_o_dispari` che stampa `pari` o `dispari`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "4" "$(pari_o_dispari 4)" "pari"
eq "7" "$(pari_o_dispari 7)" "dispari"
eq "0" "$(pari_o_dispari 0)" "pari"
```

# Suggerimenti
1. Il resto si calcola con `$(( $1 % 2 ))`.
2. Confrontalo con `-eq 0`.

# Soluzione
```bash
pari_o_dispari() {
  if [ $(( $1 % 2 )) -eq 0 ]; then
    echo "pari"
  else
    echo "dispari"
  fi
}
```
