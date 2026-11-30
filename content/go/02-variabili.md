---
title: Variabili e tipi
type: predict
xp: 20
---

# Spiegazione
Go è un linguaggio **tipizzato**: ogni variabile ha un tipo.

```go
var vite int = 3      // dichiarazione completa
nome := "Gopher"      // dichiarazione breve: il tipo viene dedotto
const max = 10        // costante
```

Tipi comuni: `int`, `float64`, `string`, `bool`.

Attenzione: la divisione tra due `int` è **intera** (`7 / 2` fa `3`). Per avere i decimali converti: `float64(7) / 2` fa `3.5`.

# Esempio
```go
a := 7
b := 2
fmt.Println(a/b, a%b, float64(a)/float64(b))  // 3 1 3.5
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```go
package main

import "fmt"

func main() {
	x := 17
	y := 5
	fmt.Println(x / y)
	fmt.Println(x % y)
	x += y
	fmt.Println(x, float64(x)/4)
	nome := "go"
	fmt.Println(nome + nome, len(nome))
}
```

# Suggerimenti
1. 17 / 5 tra interi fa 3, con resto 2.
2. Dopo `x += y`, x vale 22; 22 / 4 con i decimali fa 5.5.
3. `len` di una stringa restituisce il numero di byte (qui, di lettere).

# Soluzione
```
3
2
22 5.5
gogo 2
```
