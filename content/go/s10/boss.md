---
title: "Boss: la fabbrica di goroutine"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss di Go è una catena di montaggio.

# Esempio
```go
package main

import "fmt"

func main() {
	// scrivi qui
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```go
package main

import "fmt"

// scrivi qui Emetti, Trasforma e Riduci

func main() {
	fmt.Println("fabbrica")
}
```

# Fase 1
Scrivi `Emetti(n ...int) <-chan int`: una goroutine invia i numeri su un canale e lo chiude.

# Test 1
```go
r := []int{}
for v := range Emetti(1, 2, 3) {
	r = append(r, v)
}
eq("emessi", r, []int{1, 2, 3})
```

# Suggerimenti 1
1. Crea il canale, avvia la goroutine, restituisci il canale.
2. Ricorda `close`.

# Fase 2
Scrivi `Trasforma(in <-chan int, f func(int) int) <-chan int`: una goroutine legge da `in`, applica `f` e invia su un nuovo canale, che chiude alla fine.

# Test 2
```go
r := []int{}
for v := range Trasforma(Emetti(1, 2, 3), func(x int) int { return x * x }) {
	r = append(r, v)
}
eq("quadrati", r, []int{1, 4, 9})
```

# Suggerimenti 2
1. `for v := range in { out <- f(v) }`
2. Poi `close(out)`.

# Fase 3
Scrivi `Riduci[T any](in <-chan T, iniziale T, f func(T, T) T) T`: combina tutti i valori ricevuti (generica).

# Test 3
```go
eq("somma", Riduci(Trasforma(Emetti(1, 2, 3), func(x int) int { return x * 10 }), 0, func(a, b int) int { return a + b }), 60)
```

# Suggerimenti 3
1. `acc := iniziale` e poi `acc = f(acc, v)` per ogni valore.
2. La firma: `func Riduci[T any](in <-chan T, iniziale T, f func(T, T) T) T`.

# Suggerimenti
1. Crea il canale, avvia la goroutine, restituisci il canale.
2. Ricorda `close`.

# Soluzione
```go
package main

import "fmt"

func Emetti(n ...int) <-chan int {
	ch := make(chan int)
	go func() {
		for _, x := range n {
			ch <- x
		}
		close(ch)
	}()
	return ch
}

func Trasforma(in <-chan int, f func(int) int) <-chan int {
	out := make(chan int)
	go func() {
		for v := range in {
			out <- f(v)
		}
		close(out)
	}()
	return out
}

func Riduci[T any](in <-chan T, iniziale T, f func(T, T) T) T {
	acc := iniziale
	for v := range in {
		acc = f(acc, v)
	}
	return acc
}

func main() {
	fmt.Println(Riduci(Emetti(1, 2, 3), 0, func(a, b int) int { return a + b }))
}
```
