---
title: "Riconoscere il testo: =~"
type: code
xp: 25
---

# Spiegazione
Dentro `[[ ]]`, l'operatore `=~` controlla se il testo corrisponde a un'**espressione regolare**:

```bash
[[ "$x" =~ ^[0-9]+$ ]]          # solo cifre
[[ "$email" =~ @ ]]             # contiene una @
[[ "$s" =~ ^[A-Z] ]]            # inizia con una maiuscola
```

- `^` inizio, `$` fine
- `[0-9]` una cifra, `+` "una o più volte"

# Esempio
```bash
x="2024"
if [[ "$x" =~ ^[0-9]+$ ]]; then echo "numero"; fi
```

# Esercizio
Scrivi `e_numero` che stampa `si` se l'argomento è un numero intero (con un eventuale `-` davanti), altrimenti `no`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "42" "$(e_numero 42)" "si"
eq "-7" "$(e_numero -7)" "si"
eq "testo" "$(e_numero ciao)" "no"
eq "misto" "$(e_numero 4a)" "no"
eq "vuoto" "$(e_numero "")" "no"
```

# Suggerimenti
1. `^-?[0-9]+$`: un `-` facoltativo, poi solo cifre.
2. `?` vuol dire "zero o una volta".

# Soluzione
```bash
e_numero() {
  if [[ "$1" =~ ^-?[0-9]+$ ]]; then
    echo "si"
  else
    echo "no"
  fi
}
```
