---
title: "for come while"
type: code
xp: 25
---

# Spiegazione
Con solo la condizione, `for` ripete **finché** è vera (come il `while` di altri linguaggi):

```go
vite := 3
for vite > 0 {
	vite--
}
```

# Esempio
```go
n := 1
for n < 100 {
	n *= 2
}
fmt.Println(n)
```

# Esercizio
Completa `AnniPerRaddoppio(soldi float64) int`: ogni anno i soldi crescono del 10% (`soldi *= 1.1`); quanti anni servono per arrivare almeno al doppio?

# Codice
```go
package main

import "fmt"

func AnniPerRaddoppio(soldi float64) int {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(AnniPerRaddoppio(100))
}
```

# Test
```go
eq("da 100", AnniPerRaddoppio(100), 8)
eq("da 1", AnniPerRaddoppio(1), 8)
```

# Suggerimenti
1. Salva l'obiettivo prima del ciclo.
2. `for soldi < obiettivo {`

# Soluzione
```go
package main

import "fmt"

func AnniPerRaddoppio(soldi float64) int {
	obiettivo := soldi * 2
	anni := 0
	for soldi < obiettivo {
		soldi *= 1.1
		anni++
	}
	return anni
}

func main() {
	fmt.Println(AnniPerRaddoppio(100))
}
```
