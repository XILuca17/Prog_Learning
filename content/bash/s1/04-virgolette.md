---
title: "Virgolette doppie e singole"
type: code
xp: 25
---

# Spiegazione
- tra virgolette **doppie** le variabili vengono sostituite: `"$nome"` → `Ada`
- tra virgolette **singole** no: `'$nome'` resta `$nome`
- `${nome}` serve quando subito dopo c'è altro testo: `"${n}esimo"`

Metti sempre le variabili tra virgolette doppie: così gli spazi non creano problemi.

# Esempio
```bash
nome="Ada"
echo "Ciao $nome"
echo 'Ciao $nome'
echo "${nome}tta"
```

# Esercizio
Scrivi la funzione `scheda` che riceve nome, livello e oro e stampa ad esempio `Luna lv4 - 12 oro`. Poi `prezzo_letterale` che stampa esattamente il testo `costa $5`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "Luna" "$(scheda Luna 4 12)" "Luna lv4 - 12 oro"
eq "Bob" "$(scheda Bob 10 0)" "Bob lv10 - 0 oro"
eq "dollaro" "$(prezzo_letterale)" 'costa $5'
```

# Suggerimenti
1. `echo "$1 lv$2 - $3 oro"`
2. Con le virgolette singole il `$5` non viene sostituito.

# Soluzione
```bash
scheda() {
  echo "$1 lv$2 - $3 oro"
}

prezzo_letterale() {
  echo 'costa $5'
}
```
