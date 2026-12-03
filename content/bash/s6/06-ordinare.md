---
title: "Ordinare"
type: code
xp: 25
---

# Spiegazione
Bash non sa ordinare gli array da solo: si usano i comandi `printf` e `sort`. `printf '%s\n'` stampa un elemento per riga, `sort` li ordina (`-n` per i numeri, `-r` al contrario):

```bash
v=(pera mela banana)
printf '%s\n' "${v[@]}" | sort
printf '%s\n' 5 20 3 | sort -n
```

# Esempio
```bash
printf '%s\n' 5 20 3 | sort -n
```

# Esercizio
Scrivi `podio` che stampa, separati da spazi, i 3 numeri più alti tra gli argomenti, dal più alto (usa `sort -nr` e `head -n 3`).

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "podio" "$(podio 40 90 10 70 85)" "90 85 70"
eq "pochi" "$(podio 5 9)" "9 5"
```

# Suggerimenti
1. `printf '%s\n' "$@" | sort -nr | head -n 3`
2. `echo $r` senza virgolette mette tutto su una riga.

# Soluzione
```bash
podio() {
  local r
  r=$(printf '%s\n' "$@" | sort -nr | head -n 3)
  echo $r
}
```
