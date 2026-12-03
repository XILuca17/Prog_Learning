---
title: "Saltare un giro: continue"
type: code
xp: 25
---

# Spiegazione
`continue` salta il resto del giro e passa al successivo:

```go
for i := 1; i <= 10; i++ {
	if i%3 == 0 {
		continue   // salta i multipli di 3
	}
	fmt.Println(i)
}
```

# Esempio
```go
for i := 1; i <= 6; i++ {
	if i%2 == 0 {
		continue
	}
	fmt.Print(i, " ")
}
fmt.Println()
```

# Esercizio
Completa `FizzConta(n int) int`: quanti numeri da 1 a n **non** sono multipli né di 3 né di 5. Usa `continue` per saltare i multipli.

# Codice
```go
package main

import "fmt"

func FizzConta(n int) int {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(FizzConta(15))
}
```

# Test
```go
eq("15", FizzConta(15), 8)
eq("2", FizzConta(2), 2)
eq("0", FizzConta(0), 0)
```

# Suggerimenti
1. `if i%3 == 0 || i%5 == 0 { continue }`
2. Dopo, `conta++`.

# Soluzione
```go
package main

import "fmt"

func FizzConta(n int) int {
	conta := 0
	for i := 1; i <= n; i++ {
		if i%3 == 0 || i%5 == 0 {
			continue
		}
		conta++
	}
	return conta
}

func main() {
	fmt.Println(FizzConta(15))
}
```
