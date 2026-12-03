---
title: "Cicli annidati"
type: code
xp: 25
---

# Spiegazione
Per ogni giro del ciclo esterno, quello interno fa tutti i suoi giri:

```go
for r := 1; r <= 2; r++ {
	for c := 1; c <= 3; c++ {
		fmt.Print(r*c, " ")
	}
	fmt.Println()
}
```

# Esempio
```go
for i := 1; i <= 3; i++ {
	for j := 0; j < i; j++ {
		fmt.Print("*")
	}
	fmt.Println()
}
```

# Esercizio
Completa `Coppie(n int) int`: quante coppie (i, j) con `1 <= i < j <= n` esistono? Contale con due cicli annidati (j parte da i+1).

# Codice
```go
package main

import "fmt"

func Coppie(n int) int {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(Coppie(4))
}
```

# Test
```go
eq("4", Coppie(4), 6)
eq("10", Coppie(10), 45)
eq("1", Coppie(1), 0)
```

# Suggerimenti
1. Il ciclo interno: `for j := i + 1; j <= n; j++`.
2. Dentro, `conta++`.

# Soluzione
```go
package main

import "fmt"

func Coppie(n int) int {
	conta := 0
	for i := 1; i <= n; i++ {
		for j := i + 1; j <= n; j++ {
			conta++
		}
	}
	return conta
}

func main() {
	fmt.Println(Coppie(4))
}
```
