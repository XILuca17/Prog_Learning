---
title: "Finché non è vero: until"
type: code
xp: 25
---

# Spiegazione
`until` è il contrario di `while`: ripete **finché la condizione è falsa**.

```bash
n=1
until [ "$n" -ge 100 ]; do
  n=$(( n * 2 ))
done
```

# Esempio
```bash
x=0
until [ "$x" -ge 3 ]; do
  echo "$x"
  x=$(( x + 1 ))
done
```

# Esercizio
Scrivi `anni_per_raddoppio` che riceve una somma e stampa quanti anni servono per arrivare almeno al doppio se ogni anno cresce del 10% (calcola `soldi = soldi * 110 / 100` con gli interi). Usa `until`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "da 100" "$(anni_per_raddoppio 100)" "8"
eq "da 1000" "$(anni_per_raddoppio 1000)" "8"
```

# Suggerimenti
1. Salva l'obiettivo prima del ciclo.
2. `until [ "$soldi" -ge "$obiettivo" ]`

# Soluzione
```bash
anni_per_raddoppio() {
  soldi=$1
  obiettivo=$(( $1 * 2 ))
  anni=0
  until [ "$soldi" -ge "$obiettivo" ]; do
    soldi=$(( soldi * 110 / 100 ))
    anni=$(( anni + 1 ))
  done
  echo "$anni"
}
```
