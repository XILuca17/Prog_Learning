---
title: "Scegliere tra tanti: case"
type: code
xp: 25
---

# Spiegazione
`case` confronta un valore con dei modelli; `*)` è "tutto il resto", `;;` chiude ogni caso, `esac` chiude tutto:

```bash
case "$giorno" in
  sabato|domenica)
    echo "weekend" ;;
  lunedi)
    echo "si ricomincia" ;;
  *)
    echo "feriale" ;;
esac
```

# Esempio
```bash
animale="gatto"
case "$animale" in
  gatto) echo "miao" ;;
  cane) echo "bau" ;;
  *) echo "?" ;;
esac
```

# Esercizio
Scrivi `valore` con un `case`: `comune` → 1, `raro` → 5, `epico` o `leggendario` → 20, altrimenti 0.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "comune" "$(valore comune)" "1"
eq "raro" "$(valore raro)" "5"
eq "leggendario" "$(valore leggendario)" "20"
eq "altro" "$(valore boh)" "0"
```

# Suggerimenti
1. `case "$1" in ... esac`
2. Più modelli con `|`.

# Soluzione
```bash
valore() {
  case "$1" in
    comune) echo 1 ;;
    raro) echo 5 ;;
    epico|leggendario) echo 20 ;;
    *) echo 0 ;;
  esac
}
```
