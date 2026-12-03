---
title: "Canali"
type: code
xp: 25
---

# Spiegazione
Un **canale** (`chan T`) permette alle goroutine di **passarsi valori**: `ch <- v` invia, `v := <-ch` riceve (e aspetta finché arriva qualcosa).

```go
ch := make(chan int)
go func() {
	ch <- 42
}()
fmt.Println(<-ch)   // 42
```

# Esempio
```go
ch := make(chan string)
go func() { ch <- "ping" }()
fmt.Println(<-ch)
```

# Esercizio
Scrivi `SommaParallela(a, b []int) int`: somma `a` in una goroutine e `b` in un'altra, ognuna invia il suo risultato su un canale; ricevi i due valori e restituisci il totale.

# Codice
```go
package main

import "fmt"

func SommaParallela(a, b []int) int {
	// scrivi qui
	return -1
}

func main() {
	fmt.Println(SommaParallela([]int{1, 2}, []int{3}))
}
```

# Test
```go
eq("totale", SommaParallela([]int{1, 2, 3}, []int{10, 20}), 36)
eq("vuote", SommaParallela(nil, nil), 0)
```

# Suggerimenti
1. Una funzione d'aiuto `somma(n []int, ch chan int)` che finisce con `ch <- t`.
2. Ricevi due volte: `<-ch + <-ch`.

# Soluzione
```go
package main

import "fmt"

func somma(n []int, ch chan int) {
	t := 0
	for _, x := range n {
		t += x
	}
	ch <- t
}

func SommaParallela(a, b []int) int {
	ch := make(chan int)
	go somma(a, ch)
	go somma(b, ch)
	return <-ch + <-ch
}

func main() {
	fmt.Println(SommaParallela([]int{1, 2}, []int{3}))
}
```
