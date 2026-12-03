---
title: "Chiudere e scorrere un canale"
type: code
xp: 25
---

# Spiegazione
Chi invia può **chiudere** il canale con `close(ch)` per dire "ho finito". `range` su un canale riceve valori finché non viene chiuso. Un canale **bufferizzato** (`make(chan int, 10)`) accetta valori senza aspettare finché non è pieno.

```go
ch := make(chan int, 3)
go func() {
	for i := 1; i <= 3; i++ {
		ch <- i
	}
	close(ch)
}()
for v := range ch {
	fmt.Println(v)
}
```

# Esempio
```go
ch := make(chan string, 2)
ch <- "a"
ch <- "b"
close(ch)
for s := range ch {
	fmt.Print(s)
}
fmt.Println()
```

# Esercizio
Scrivi `Generatore(n int) <-chan int` che restituisce un canale da cui si ricevono i numeri da 1 a n (inviati da una goroutine, che poi lo chiude), e `Raccogli(ch <-chan int) []int` che li raccoglie con `range`.

# Codice
```go
package main

import "fmt"

// scrivi qui Generatore e Raccogli

func main() {
	fmt.Println("canali")
}
```

# Test
```go
eq("da 1 a 4", Raccogli(Generatore(4)), []int{1, 2, 3, 4})
eq("zero", Raccogli(Generatore(0)), []int{})
```

# Suggerimenti
1. La goroutine finisce con `close(ch)`, altrimenti `range` aspetta per sempre.
2. `<-chan int` è un canale da cui si può solo ricevere.

# Soluzione
```go
package main

import "fmt"

func Generatore(n int) <-chan int {
	ch := make(chan int)
	go func() {
		for i := 1; i <= n; i++ {
			ch <- i
		}
		close(ch)
	}()
	return ch
}

func Raccogli(ch <-chan int) []int {
	r := []int{}
	for v := range ch {
		r = append(r, v)
	}
	return r
}

func main() {
	fmt.Println(Raccogli(Generatore(3)))
}
```
