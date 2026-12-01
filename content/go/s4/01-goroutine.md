---
title: Goroutine e WaitGroup
type: code
xp: 30
---

# Spiegazione
Una **goroutine** è una funzione che gira **in parallelo** al resto del programma. Si avvia con la parola `go`:

```go
go lavora(1)      // parte e il programma prosegue subito
```

Le goroutine sono leggerissime: un programma Go può averne migliaia. Per **aspettare** che finiscano si usa `sync.WaitGroup`:

```go
var wg sync.WaitGroup
for i := 0; i < 3; i++ {
	wg.Add(1)
	go func(n int) {
		defer wg.Done()
		fmt.Println("lavoro", n)
	}(i)
}
wg.Wait()        // aspetta che tutte abbiano chiamato Done
```

Quando più goroutine modificano la stessa variabile serve un **mutex** (`sync.Mutex`) con `Lock()`/`Unlock()`, altrimenti si ha una *race condition*.

# Esempio
```go
var mu sync.Mutex
conteggio := 0
// in ogni goroutine:
mu.Lock()
conteggio++
mu.Unlock()
```

# Esercizio
Scrivi `QuadratiInParallelo(numeri []int) []int`: calcola il quadrato di ogni numero in una **goroutine separata** e restituisce i risultati **nello stesso ordine** dei numeri. Poi `SommaConcorrente(n int) int`: avvia `n` goroutine, ognuna aggiunge il proprio indice `i` (da 1 a n) a un totale condiviso protetto da un mutex.

# Codice
```go
package main

import (
	"fmt"
	"sync"
)

// scrivi qui

func main() {
	fmt.Println(QuadratiInParallelo([]int{1, 2, 3}))
}
```

# Test
```go
eq("quadrati in ordine", QuadratiInParallelo([]int{3, 1, 4, 1, 5}), []int{9, 1, 16, 1, 25})
eq("vuota", len(QuadratiInParallelo(nil)), 0)
eq("somma concorrente", SommaConcorrente(100), 5050)
```

# Suggerimenti
1. Crea la slice dei risultati con `make([]int, len(numeri))`: ogni goroutine scrive nella **sua** posizione, quindi non serve un mutex.
2. Passa l'indice alla goroutine come argomento: `go func(i int) { ... }(i)`.
3. In `SommaConcorrente` proteggi `totale += i` con `mu.Lock()` e `mu.Unlock()`, e aspetta tutto con `wg.Wait()`.

# Soluzione
```go
package main

import (
	"fmt"
	"sync"
)

func QuadratiInParallelo(numeri []int) []int {
	risultati := make([]int, len(numeri))
	var wg sync.WaitGroup
	for i, n := range numeri {
		wg.Add(1)
		go func(i, n int) {
			defer wg.Done()
			risultati[i] = n * n
		}(i, n)
	}
	wg.Wait()
	return risultati
}

func SommaConcorrente(n int) int {
	var wg sync.WaitGroup
	var mu sync.Mutex
	totale := 0
	for i := 1; i <= n; i++ {
		wg.Add(1)
		go func(i int) {
			defer wg.Done()
			mu.Lock()
			totale += i
			mu.Unlock()
		}(i)
	}
	wg.Wait()
	return totale
}

func main() {
	fmt.Println(QuadratiInParallelo([]int{1, 2, 3}))
}
```
