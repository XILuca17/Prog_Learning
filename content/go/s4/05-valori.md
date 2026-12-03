---
title: "Funzioni come valori"
type: code
xp: 25
---

# Spiegazione
Le funzioni sono **valori**: si possono salvare in variabili e passare ad altre funzioni. Il tipo si scrive così: `func(int) int`.

```go
doppio := func(n int) int { return n * 2 }
fmt.Println(doppio(4))

func Applica(f func(int) int, x int) int {
	return f(x)
}
```

# Esempio
```go
quadrato := func(x int) int { return x * x }
fmt.Println(quadrato(9))
```

# Esercizio
Scrivi `Mappa(numeri []int, f func(int) int) []int` che restituisce una **nuova** slice con `f` applicata a ogni numero (usa `append`).

# Codice
```go
package main

import "fmt"

func Mappa(numeri []int, f func(int) int) []int {
	// scrivi qui
	return nil
}

func main() {
	fmt.Println(Mappa([]int{1, 2}, func(x int) int { return x * 10 }))
}
```

# Test
```go
eq("per 10", Mappa([]int{1, 2, 3}, func(x int) int { return x * 10 }), []int{10, 20, 30})
eq("vuota", Mappa([]int{}, func(x int) int { return x }), []int{})
```

# Suggerimenti
1. Parti da `r := []int{}`.
2. `r = append(r, f(n))`

# Soluzione
```go
package main

import "fmt"

func Mappa(numeri []int, f func(int) int) []int {
	r := []int{}
	for _, n := range numeri {
		r = append(r, f(n))
	}
	return r
}

func main() {
	fmt.Println(Mappa([]int{1, 2}, func(x int) int { return x * 10 }))
}
```
