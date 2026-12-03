---
title: "Più casi: elif"
type: code
xp: 25
---

# Spiegazione
```bash
if [ "$voto" -ge 9 ]; then
  echo "ottimo"
elif [ "$voto" -ge 6 ]; then
  echo "sufficiente"
else
  echo "insufficiente"
fi
```

# Esempio
```bash
t=18
if [ "$t" -gt 25 ]; then
  echo "caldo"
elif [ "$t" -gt 15 ]; then
  echo "mite"
else
  echo "freddo"
fi
```

# Esercizio
Scrivi `rango` che stampa `oro` se almeno 90, `argento` se almeno 70, `bronzo` se almeno 50, altrimenti `nessuno`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "95" "$(rango 95)" "oro"
eq "70" "$(rango 70)" "argento"
eq "55" "$(rango 55)" "bronzo"
eq "10" "$(rango 10)" "nessuno"
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. Ogni `elif` ha il suo `then`.

# Soluzione
```bash
rango() {
  if [ "$1" -ge 90 ]; then
    echo "oro"
  elif [ "$1" -ge 70 ]; then
    echo "argento"
  elif [ "$1" -ge 50 ]; then
    echo "bronzo"
  else
    echo "nessuno"
  fi
}
```
