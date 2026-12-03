---
title: "Dati condivisi: Mutex"
type: code
xp: 25
---

# Spiegazione
Se più goroutine modificano la **stessa** variabile, i risultati si mescolano (*race condition*). Un `sync.Mutex` fa entrare una goroutine alla volta:

```go
var mu sync.Mutex
mu.Lock()
contatore++
mu.Unlock()
```

# Esempio
```go
var mu sync.Mutex
n := 0
mu.Lock()
n++
mu.Unlock()
fmt.Println(n)
```

# Esercizio
Scrivi `ContaParallelo(goroutine, giri int) int`: avvia `goroutine` goroutine che incrementano **lo stesso** contatore `giri` volte ciascuna, proteggendolo con un `Mutex`; restituisci il totale.

# Codice
```go
package main

import (
	"fmt"
	"sync"
)

func ContaParallelo(goroutine, giri int) int {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(ContaParallelo(4, 100))
}
```

# Test
```go
eq("4 x 1000", ContaParallelo(4, 1000), 4000)
eq("nessuna", ContaParallelo(0, 5), 0)
```

# Suggerimenti
1. Serve anche un `WaitGroup` per aspettare tutte le goroutine.
2. `mu.Lock()` / `n++` / `mu.Unlock()`

# Soluzione
```go
package main

import (
	"fmt"
	"sync"
)

func ContaParallelo(goroutine, giri int) int {
	var mu sync.Mutex
	var wg sync.WaitGroup
	n := 0
	for g := 0; g < goroutine; g++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for i := 0; i < giri; i++ {
				mu.Lock()
				n++
				mu.Unlock()
			}
		}()
	}
	wg.Wait()
	return n
}

func main() {
	fmt.Println(ContaParallelo(4, 100))
}
```
