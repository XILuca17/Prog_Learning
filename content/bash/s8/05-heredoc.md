---
title: "Testi lunghi: here-doc"
type: code
xp: 25
---

# Spiegazione
Un **here-doc** passa più righe di testo come input, fino alla parola di chiusura:

```bash
cat > config.txt <<FINE
nome=PixelCode
livello=3
FINE
```

Le variabili dentro vengono sostituite (a meno che la parola sia tra virgolette: `<<'FINE'`).

# Esempio
```bash
nome="Ada"
cat <<FINE
Ciao $nome
benvenuta
FINE
```

# Esercizio
Scrivi `crea_scheda` che riceve un nome di file, un nome e un livello, e scrive nel file (sostituendolo) queste tre righe con un here-doc:

```
[eroe]
nome=NOME
livello=LIVELLO
```

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
crea_scheda eroe.ini Ada 7
eq "file" "$(cat eroe.ini)" "$(printf '[eroe]\nnome=Ada\nlivello=7')"
crea_scheda eroe.ini Bob 2
eq "sostituito" "$(grep -c nome eroe.ini)" "1"
```

# Suggerimenti
1. `cat > "$1" <<FINE` ... `FINE`
2. La parola di chiusura deve stare da sola sulla riga, senza spazi davanti.

# Soluzione
```bash
crea_scheda() {
  cat > "$1" <<FINE
[eroe]
nome=$2
livello=$3
FINE
}
```
