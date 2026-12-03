---
title: "Codici di uscita: $?"
type: code
xp: 25
---

# Spiegazione
Ogni comando, finendo, restituisce un **codice di uscita**: `0` se è andato bene, un altro numero se no. `$?` contiene quello dell'ultimo comando:

```bash
grep -q "drago" file.txt
echo $?    # 0 se l'ha trovato, 1 se no
```

`grep -q` non stampa niente: serve solo il codice.

# Esempio
```bash
ls /cartella_che_non_esiste 2> /dev/null
echo "codice: $?"
```

# Esercizio
Scrivi `contiene` che riceve un testo e una parola e restituisce vero (0) se la parola è nel testo, senza stampare niente (usa `grep -q`).

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
check "trovata" contiene "il drago rosso" drago
check "non trovata" eval '! contiene "il drago rosso" elfo'
eq "silenziosa" "$(contiene "abc" b)" ""
```

# Suggerimenti
1. `echo "$1" | grep -q "$2"`
2. Il codice dell'ultimo comando diventa quello della funzione.

# Soluzione
```bash
contiene() {
  echo "$1" | grep -q "$2"
}
```
