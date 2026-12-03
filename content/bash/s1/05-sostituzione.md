---
title: "Il risultato di un comando: $( )"
type: code
xp: 25
---

# Spiegazione
`$( comando )` esegue un comando e ne usa l'**output** come valore:

```bash
oggi=$(date +%Y)
n=$(echo "ciao" | wc -c)
doppio_di_tre=$(doppio 3)
```

# Esempio
```bash
parole=$(echo "uno due tre" | wc -w)
echo "Ci sono $parole parole"
```

# Esercizio
Data la funzione `quadrato`, scrivi `somma_quadrati` che riceve due numeri e stampa la somma dei loro quadrati, **usando** `$(quadrato ...)`.

# Codice
```bash
quadrato() {
  echo $(( $1 * $1 ))
}

# scrivi qui la funzione somma_quadrati
```

# Test
```bash
eq "3 e 4" "$(somma_quadrati 3 4)" "25"
eq "0 e 5" "$(somma_quadrati 0 5)" "25"
```

# Suggerimenti
1. `a=$(quadrato "$1")`
2. Poi `echo $(( a + b ))`.

# Soluzione
```bash
quadrato() {
  echo $(( $1 * $1 ))
}

somma_quadrati() {
  a=$(quadrato "$1")
  b=$(quadrato "$2")
  echo $(( a + b ))
}
```
