---
title: "Variabili"
type: code
xp: 25
---

# Spiegazione
Una variabile si crea con `nome=valore` (**senza spazi** attorno all'`=`!) e si legge con `$nome`:

```bash
eroe="Ada"
vite=3
echo "$eroe ha $vite vite"
```

# Esempio
```bash
citta="Roma"
echo "Abito a $citta"
```

# Esercizio
Crea `pianeta` con `Marte` e `lune` con `2`, poi stampa `Marte ha 2 lune`.

# Codice
```bash
# scrivi qui
```

# Output atteso
```
Marte ha 2 lune
```

# Suggerimenti
1. `pianeta="Marte"` senza spazi.
2. `echo "$pianeta ha $lune lune"`

# Soluzione
```bash
pianeta="Marte"
lune=2
echo "$pianeta ha $lune lune"
```
