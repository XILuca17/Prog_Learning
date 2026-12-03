---
title: "Funzioni generiche"
type: code
xp: 25
---

# Spiegazione
Con i **generici** una funzione lavora con tipi diversi. Il tipo è un parametro tra quadre, con un **vincolo** che dice cosa deve saper fare:

```go
type Numero interface {
	~int | ~float64
}

func Somma[T Numero](s []T) T {
	var t T
	for _, x := range s {
		t += x
	}
	return t
}
Somma([]int{1, 2})        // 3
Somma([]float64{0.5, 1})  // 1.5
```

`comparable` è un vincolo già pronto: i tipi confrontabili con `==`.

# Esempio
```go
func Primo[T any](s []T) T {
	return s[0]
}
```

# Esercizio
Scrivi `Contiene[T comparable](s []T, x T) bool` e `Filtra[T any](s []T, f func(T) bool) []T`.

# Codice
```go
package main

import "fmt"

// scrivi qui Contiene e Filtra

func main() {
	fmt.Println("generici")
}
```

# Test
```go
eq("int", Contiene([]int{1, 2, 3}, 2), true)
eq("string", Contiene([]string{"re"}, "orco"), false)
eq("filtra", Filtra([]int{1, 2, 3, 4}, func(n int) bool { return n%2 == 0 }), []int{2, 4})
eq("filtra parole", Filtra([]string{"re", "drago"}, func(s string) bool { return len(s) > 2 }), []string{"drago"})
```

# Suggerimenti
1. `func Contiene[T comparable](s []T, x T) bool {`
2. In `Filtra` parti da `r := []T{}`.

# Soluzione
```go
package main

import "fmt"

func Contiene[T comparable](s []T, x T) bool {
	for _, v := range s {
		if v == x {
			return true
		}
	}
	return false
}

func Filtra[T any](s []T, f func(T) bool) []T {
	r := []T{}
	for _, v := range s {
		if f(v) {
			r = append(r, v)
		}
	}
	return r
}

func main() {
	fmt.Println(Contiene([]string{"a"}, "a"))
}
```
