---
title: "Il ciclo for"
type: code
xp: 25
---

# Spiegazione
Go ha **un solo** ciclo: `for`. La forma classica ha tre parti: inizio; condizione; passo.

```go
for i := 0; i < 3; i++ {
	fmt.Println("giro", i)
}
```

`i++` aumenta di 1 (`i--` diminuisce).

# Esempio
```go
for i := 1; i <= 3; i++ {
	fmt.Println(i * 10)
}
```

# Esercizio
Dentro `main`, stampa i numeri da 1 a 5, uno per riga.

# Codice
```go
package main

import "fmt"

func main() {
	// scrivi qui
}
```

# Test
```go
check("da 1 a 5", OUTPUT == "1\n2\n3\n4\n5\n", "attesi i numeri da 1 a 5, uno per riga")
```

# Suggerimenti
1. `for i := 1; i <= 5; i++ {`
2. Nel ciclo `fmt.Println(i)`.

# Soluzione
```go
package main

import "fmt"

func main() {
	for i := 1; i <= 5; i++ {
		fmt.Println(i)
	}
}
```
