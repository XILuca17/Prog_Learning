---
title: "Messaggi di errore: >&2"
type: code
xp: 25
---

# Spiegazione
I programmi hanno due uscite: lo **standard output** (i risultati) e lo **standard error** (gli errori). I messaggi di errore vanno su stderr con `>&2`, così non si mescolano ai risultati:

```bash
echo "file non trovato" >&2
comando 2> /dev/null      # butta via gli errori
comando 2>&1              # unisce gli errori all'output
```

# Esempio
```bash
echo "risultato"
echo "attenzione!" >&2
```

# Esercizio
Scrivi `dividi` che stampa `a / b` (divisione intera); se b è 0, stampa `errore: divisione per zero` **su stderr** e restituisce 1.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "normale" "$(dividi 17 5)" "3"
eq "stdout vuoto" "$(dividi 4 0 2> /dev/null)" ""
eq "stderr" "$(dividi 4 0 2>&1)" "errore: divisione per zero"
check "codice 1" eval '! dividi 4 0 2> /dev/null'
```

# Suggerimenti
1. `echo "..." >&2` e poi `return 1`.
2. Il risultato normale va con un semplice `echo`.

# Soluzione
```bash
dividi() {
  if [ "$2" -eq 0 ]; then
    echo "errore: divisione per zero" >&2
    return 1
  fi
  echo $(( $1 / $2 ))
}
```
