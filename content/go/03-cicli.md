---
title: Il ciclo for
type: bug
xp: 25
---

# Spiegazione
Go ha **un solo** ciclo: `for`. Ma si può usare in tre modi:

```go
for i := 0; i < 5; i++ { ... }   // classico
for condizione { ... }           // come un "while"
for { ... }                      // infinito (si esce con break)
```

Le condizioni si scrivono con `if` **senza parentesi** attorno alla condizione, ma le graffe sono obbligatorie:

```go
if n%2 == 0 {
	fmt.Println("pari")
} else {
	fmt.Println("dispari")
}
```

# Esempio
```go
somma := 0
for i := 1; i <= 3; i++ {
	somma += i
}
fmt.Println(somma)  // 6
```

# Esercizio
La funzione `Fattoriale(n int) int` deve calcolare n! = 1 × 2 × … × n (e 0! = 1). Ci sono dei bug: correggili.

# Codice
```go
package main

import "fmt"

func Fattoriale(n int) int {
	risultato := 0
	for i := 1; i < n; i++ {
		risultato *= i
	}
	return risultato
}

func main() {
	fmt.Println(Fattoriale(5))
}
```

# Test
```go
eq("0! = 1", Fattoriale(0), 1)
eq("1! = 1", Fattoriale(1), 1)
eq("5! = 120", Fattoriale(5), 120)
eq("10! = 3628800", Fattoriale(10), 3628800)
```

# Suggerimenti
1. Se il risultato parte da 0, moltiplicandolo resterà sempre 0.
2. Il ciclo deve includere anche `n`: guarda la condizione `i < n`.

# Soluzione
```go
package main

import "fmt"

func Fattoriale(n int) int {
	risultato := 1
	for i := 1; i <= n; i++ {
		risultato *= i
	}
	return risultato
}

func main() {
	fmt.Println(Fattoriale(5))
}
```
