---
title: "Leggere il codice"
type: predict
xp: 20
---

# Spiegazione
Ricorda: tra interi `/` è intera, `Println` separa i valori con spazi, `Print` non va a capo e non mette spazi tra stringhe.

# Esempio
```go
fmt.Print("a")
fmt.Print("b")
fmt.Println()
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```go
package main

import "fmt"

func main() {
	x, y := 7, 2
	fmt.Println(x / y)
	fmt.Println(float64(x) / 2)
	fmt.Println("x", x, "y", y)
	fmt.Print("A", "B")
	fmt.Println()
	fmt.Printf("%d-%d\n", y, x)
}
```

# Suggerimenti
1. `float64(7) / 2` è 3.5.
2. `Print` tra due stringhe non mette spazi.

# Soluzione
```
3
3.5
x 7 y 2
AB
2-7
```
