---
title: Funzioni come valori e closure
type: predict
xp: 25
---

# Spiegazione
In Go le funzioni sono **valori**: si possono assegnare a variabili, passare ad altre funzioni e restituire.

```go
doppio := func(x int) int { return x * 2 }
applica := func(f func(int) int, v int) int { return f(v) }
```

Una **closure** cattura le variabili dell'ambiente esterno e le "ricorda":

```go
func contatore() func() int {
	n := 0
	return func() int {
		n++
		return n
	}
}
```

Le funzioni **variadiche** accettano un numero qualsiasi di argomenti: `func Somma(nums ...int) int`. Si può passare una slice con `Somma(s...)`.

# Esempio
```go
somma := func(nums ...int) (t int) {   // valore di ritorno con nome
	for _, n := range nums {
		t += n
	}
	return
}
fmt.Println(somma(1, 2, 3))   // 6
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```go
package main

import "fmt"

func generatore(passo int) func() int {
	valore := 0
	return func() int {
		valore += passo
		return valore
	}
}

func massimo(primo int, altri ...int) int {
	m := primo
	for _, x := range altri {
		if x > m {
			m = x
		}
	}
	return m
}

func main() {
	a := generatore(3)
	b := generatore(10)
	fmt.Println(a(), a(), b(), a())
	nums := []int{4, 9, 2}
	fmt.Println(massimo(1), massimo(1, nums...))
	ops := map[string]func(int, int) int{
		"somma": func(x, y int) int { return x + y },
		"prod":  func(x, y int) int { return x * y },
	}
	fmt.Println(ops["prod"](ops["somma"](2, 3), 4))
}
```

# Suggerimenti
1. `a` e `b` hanno ognuno la propria variabile `valore`: `a` avanza di 3, `b` di 10.
2. `massimo(1)` non riceve altri valori; `nums...` passa la slice come argomenti variadici.
3. Prima si calcola la somma 2 + 3, poi il prodotto per 4.

# Soluzione
```
3 6 10 9
1 9
20
```
