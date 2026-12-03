---
title: "Closure: funzioni che ricordano"
type: code
xp: 25
---

# Spiegazione
Una funzione creata dentro un'altra **ricorda** le variabili intorno a sé (*closure*), anche dopo che la funzione esterna è finita:

```go
func Contatore() func() int {
	n := 0
	return func() int {
		n++
		return n
	}
}
c := Contatore()
c()   // 1
c()   // 2
```

# Esempio
```go
func Moltiplicatore(k int) func(int) int {
	return func(x int) int { return x * k }
}
```

# Esercizio
Scrivi `Salvadanaio() func(int) int`: restituisce una funzione che aggiunge l'importo al totale (che parte da 0) e restituisce il totale aggiornato.

# Codice
```go
package main

import "fmt"

func Salvadanaio() func(int) int {
	// scrivi qui
	return nil
}

func main() {
	metti := Salvadanaio()
	fmt.Println(metti)
}
```

# Test
```go
a := Salvadanaio()
eq("primo", a(5), 5)
eq("secondo", a(10), 15)
b := Salvadanaio()
eq("indipendente", b(1), 1)
```

# Suggerimenti
1. `totale := 0` fuori dalla funzione interna.
2. La funzione interna fa `totale += importo`.

# Soluzione
```go
package main

import "fmt"

func Salvadanaio() func(int) int {
	totale := 0
	return func(importo int) int {
		totale += importo
		return totale
	}
}

func main() {
	metti := Salvadanaio()
	fmt.Println(metti(5))
}
```
