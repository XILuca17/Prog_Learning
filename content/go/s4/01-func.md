---
title: "Definire una funzione"
type: code
xp: 25
---

# Spiegazione
Una funzione indica il **tipo** di ogni parametro e del risultato. Parametri vicini dello stesso tipo si possono raggruppare:

```go
func Area(base, altezza int) int {
	return base * altezza
}
```

In Go i nomi che iniziano con la **maiuscola** sono "esportati" (visibili da altri pacchetti).

# Esempio
```go
func Doppio(n int) int {
	return n * 2
}
```

# Esercizio
Scrivi `Perimetro(base, altezza int) int` per un rettangolo.

# Codice
```go
package main

import "fmt"

// scrivi qui la funzione Perimetro

func main() {
	fmt.Println("rettangoli")
}
```

# Test
```go
eq("3x4", Perimetro(3, 4), 14)
eq("1x1", Perimetro(1, 1), 4)
```

# Suggerimenti
1. `func Perimetro(base, altezza int) int {`
2. `return 2 * (base + altezza)`

# Soluzione
```go
package main

import "fmt"

func Perimetro(base, altezza int) int {
	return 2 * (base + altezza)
}

func main() {
	fmt.Println(Perimetro(3, 4))
}
```
