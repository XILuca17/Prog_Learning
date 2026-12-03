---
title: "Goroutine e WaitGroup"
type: code
xp: 25
---

# Spiegazione
`go f()` avvia `f` in una **goroutine**: un lavoro che procede in parallelo. Il programma però non aspetta: per attendere che finiscano si usa `sync.WaitGroup`.

```go
var wg sync.WaitGroup
for i := 0; i < 3; i++ {
	wg.Add(1)
	go func(n int) {
		defer wg.Done()
		fmt.Println("lavoro", n)
	}(i)
}
wg.Wait()   // aspetta tutte le goroutine
```

# Esempio
```go
var wg sync.WaitGroup
wg.Add(1)
go func() {
	defer wg.Done()
	fmt.Println("in parallelo")
}()
wg.Wait()
```

# Esercizio
Scrivi `Quadrati(n []int) []int`: calcola il quadrato di ogni numero **in una goroutine per elemento**, scrivendo ognuno nella sua posizione di una slice creata con `make`, e aspetta con un `WaitGroup`.

# Codice
```go
package main

import (
	"fmt"
	"sync"
)

func Quadrati(n []int) []int {
	// scrivi qui
	return nil
}

func main() {
	fmt.Println(Quadrati([]int{1, 2, 3}))
}
```

# Test
```go
eq("quadrati", Quadrati([]int{1, 2, 3, 4}), []int{1, 4, 9, 16})
eq("vuota", Quadrati([]int{}), []int{})
```

# Suggerimenti
1. `r := make([]int, len(n))`: ogni goroutine scrive solo nella sua cella.
2. `wg.Add(1)` prima di `go`, `defer wg.Done()` dentro.

# Soluzione
```go
package main

import (
	"fmt"
	"sync"
)

func Quadrati(n []int) []int {
	r := make([]int, len(n))
	var wg sync.WaitGroup
	for i, x := range n {
		wg.Add(1)
		go func(i, x int) {
			defer wg.Done()
			r[i] = x * x
		}(i, x)
	}
	wg.Wait()
	return r
}

func main() {
	fmt.Println(Quadrati([]int{1, 2, 3}))
}
```
