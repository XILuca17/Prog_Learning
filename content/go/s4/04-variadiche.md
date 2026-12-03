---
title: "Funzioni variadiche"
type: code
xp: 25
---

# Spiegazione
Con `...` una funzione accetta **quanti argomenti vuoi** dello stesso tipo; dentro, sono una slice:

```go
func Somma(numeri ...int) int {
	t := 0
	for _, n := range numeri {
		t += n
	}
	return t
}
Somma(1, 2, 3)        // 6
Somma()               // 0
s := []int{4, 5}
Somma(s...)           // passa una slice esistente
```

# Esempio
```go
func Saluta(nomi ...string) {
	for _, n := range nomi {
		fmt.Println("Ciao", n)
	}
}
```

# Esercizio
Scrivi `Massimo(primo int, altri ...int) int`: il più grande tra tutti i numeri passati (almeno uno).

# Codice
```go
package main

import "fmt"

// scrivi qui la funzione Massimo

func main() {
	fmt.Println("massimo")
}
```

# Test
```go
eq("tre numeri", Massimo(3, 9, 2), 9)
eq("uno solo", Massimo(-4), -4)
eq("da slice", Massimo(1, []int{7, 8}...), 8)
```

# Suggerimenti
1. `altri` è una `[]int`.
2. Parti da `m := primo`.

# Soluzione
```go
package main

import "fmt"

func Massimo(primo int, altri ...int) int {
	m := primo
	for _, n := range altri {
		if n > m {
			m = n
		}
	}
	return m
}

func main() {
	fmt.Println(Massimo(3, 9, 2))
}
```
