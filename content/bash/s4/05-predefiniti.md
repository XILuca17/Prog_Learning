---
title: "Valori predefiniti"
type: code
xp: 25
---

# Spiegazione
`${1:-valore}` usa il primo argomento, oppure `valore` se manca o è vuoto:

```bash
saluta() {
  local nome=${1:-straniero}
  echo "Ciao, $nome!"
}
saluta        # Ciao, straniero!
saluta Ada    # Ciao, Ada!
```

# Esempio
```bash
colore=${COLORE:-blu}
echo "$colore"
```

# Esercizio
Scrivi `barra` che riceve `pieni`, `totale` (predefinito 10) e `simbolo` (predefinito `#`) e stampa `pieni` simboli seguiti da trattini fino a `totale` (`barra 3 5` → `###--`).

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "predefiniti" "$(barra 3)" "###-------"
eq "totale" "$(barra 3 5)" "###--"
eq "simbolo" "$(barra 2 4 '*')" "**--"
```

# Suggerimenti
1. `local totale=${2:-10}`
2. Costruisci il testo in un ciclo: `s="$s$simbolo"`.

# Soluzione
```bash
barra() {
  local pieni=$1
  local totale=${2:-10}
  local simbolo=${3:-#}
  local s=""
  local i
  for (( i = 0; i < totale; i++ )); do
    if [ "$i" -lt "$pieni" ]; then
      s="$s$simbolo"
    else
      s="$s-"
    fi
  done
  echo "$s"
}
```
