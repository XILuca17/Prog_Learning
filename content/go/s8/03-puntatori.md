---
title: "Puntatori"
type: code
xp: 25
---

# Spiegazione
Go passa le variabili **per copia**. Un **puntatore** (`*int`) contiene invece l'**indirizzo** di una variabile, così una funzione può modificarla:

```go
func Azzera(n *int) {
	*n = 0        // *n è "la variabile puntata"
}
x := 5
Azzera(&x)        // &x è "l'indirizzo di x"
// ora x vale 0
```

# Esempio
```go
func Raddoppia(n *int) {
	*n *= 2
}

v := 4
Raddoppia(&v)
fmt.Println(v)
```

# Esercizio
Scrivi `Scambia(a, b *int)` che scambia i valori delle due variabili.

# Codice
```go
package main

import "fmt"

func Scambia(a, b *int) {
	// scrivi qui
}

func main() {
	x, y := 1, 2
	Scambia(&x, &y)
	fmt.Println(x, y)
}
```

# Test
```go
x, y := 1, 2
Scambia(&x, &y)
eq("x", x, 2)
eq("y", y, 1)
```

# Suggerimenti
1. `*a, *b = *b, *a` scambia in una riga.
2. Si chiama con `Scambia(&x, &y)`.

# Soluzione
```go
package main

import "fmt"

func Scambia(a, b *int) {
	*a, *b = *b, *a
}

func main() {
	x, y := 1, 2
	Scambia(&x, &y)
	fmt.Println(x, y)
}
```
