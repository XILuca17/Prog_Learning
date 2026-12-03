---
title: "Controllare gli argomenti"
type: code
xp: 25
---

# Spiegazione
Uno script robusto controlla di aver ricevuto ciò che serve, e se no spiega come usarlo:

```bash
saluta() {
  if [ "$#" -ne 1 ]; then
    echo "uso: saluta NOME" >&2
    return 2
  fi
  echo "Ciao $1"
}
```

# Esempio
```bash
f() {
  [ "$#" -ge 1 ] || { echo "manca un argomento" >&2; return 1; }
  echo "ok: $1"
}
f pixel
```

# Esercizio
Scrivi `area` che riceve base e altezza: se gli argomenti non sono esattamente 2 o non sono numeri interi positivi, stampa `uso: area BASE ALTEZZA` su stderr e restituisce 2; altrimenti stampa l'area.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "ok" "$(area 3 4)" "12"
eq "pochi" "$(area 3 2>&1)" "uso: area BASE ALTEZZA"
eq "lettere" "$(area 3 x 2>&1)" "uso: area BASE ALTEZZA"
area 1 2 3 2> /dev/null
eq "codice" "$?" "2"
```

# Suggerimenti
1. Controlla `$#` e poi i due numeri con `=~ ^[0-9]+$`.
2. `return 2` dopo il messaggio.

# Soluzione
```bash
area() {
  if [ "$#" -ne 2 ] || ! [[ "$1" =~ ^[0-9]+$ ]] || ! [[ "$2" =~ ^[0-9]+$ ]]; then
    echo "uso: area BASE ALTEZZA" >&2
    return 2
  fi
  echo $(( $1 * $2 ))
}
```
