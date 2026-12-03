---
title: "Collegare comandi: |"
type: code
xp: 25
---

# Spiegazione
La **pipe** `|` passa l'output di un comando come input al successivo. Con `<<<` si passa un testo come input:

```bash
echo "uno due tre" | wc -w      # 3 parole
tr 'a-z' 'A-Z' <<< "ciao"       # CIAO
```

Una funzione può leggere l'input con altri comandi: `conta() { wc -l; }`.

# Esempio
```bash
echo "banana" | tr 'a' 'o' | tr 'b' 'B'
```

# Esercizio
Scrivi `urla` che legge il testo dall'**input** (non dagli argomenti!) e lo stampa in maiuscolo con un `!` alla fine. Si userà così: `echo ciao | urla`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "ciao" "$(echo ciao | urla)" "CIAO!"
eq "frase" "$(urla <<< "al lupo")" "AL LUPO!"
```

# Suggerimenti
1. Dentro la funzione, `tr` legge l'input della funzione.
2. `s=$(tr 'a-z' 'A-Z')` e poi `echo "$s!"`.

# Soluzione
```bash
urla() {
  local s
  s=$(tr 'a-z' 'A-Z')
  echo "$s!"
}
```
