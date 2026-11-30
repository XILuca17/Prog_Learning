---
title: Variabili e $
type: bug
xp: 20
---

# Spiegazione
In Bash una variabile si crea **senza spazi** attorno all'uguale e si legge con il dollaro:

```bash
nome="Ada"          # giusto
# nome = "Ada"      # sbagliato: Bash pensa che "nome" sia un comando!
echo "Ciao $nome"
```

- tra virgolette **doppie** le variabili vengono espanse; tra apici **singoli** no
- per i calcoli interi si usa `$(( ... ))`: `echo $(( 3 + 4 ))`
- `$( comando )` inserisce l'output di un comando

# Esempio
```bash
mele=5
pere=3
totale=$(( mele + pere ))
echo "Frutti: $totale"
```

# Esercizio
Lo script deve stampare `Ho 12 monete` e poi `Dopo l'acquisto: 7`. Ci sono degli errori: correggili.

# Codice
```bash
monete = 12
echo 'Ho $monete monete'
prezzo=5
resto=$(( monete - prezzo ))
echo "Dopo l'acquisto: resto"
```

# Output atteso
```
Ho 12 monete
Dopo l'acquisto: 7
```

# Suggerimenti
1. Nell'assegnazione non devono esserci spazi attorno a `=`.
2. Gli apici singoli non espandono le variabili: usa le virgolette doppie.
3. Per leggere il valore di una variabile serve il `$` davanti.

# Soluzione
```bash
monete=12
echo "Ho $monete monete"
prezzo=5
resto=$(( monete - prezzo ))
echo "Dopo l'acquisto: $resto"
```
