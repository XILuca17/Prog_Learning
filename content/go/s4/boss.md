---
title: "Boss finale: il pool di lavoratori"
type: boss
xp: 200
---

# Spiegazione
L'ultimo guardiano del mondo Go è il **Signore delle Goroutine**. Per sconfiggerlo costruirai il pattern più famoso della concorrenza in Go: un **pool di lavoratori**, con **goroutine, canali, WaitGroup, mutex, select e generici**.

# Esempio
```go
lavori := make(chan int)
risultati := make(chan int)
```

# Esercizio
Un pool esegue dei lavori (funzioni) usando un numero fisso di goroutine "lavoratrici".

# Codice
```go
package main

import (
	"errors"
	"fmt"
	"sync"
	"time"
)

type Risultato[T any] struct {
	Indice int
	Valore T
	Err    error
}

func main() {
	fmt.Println("pool")
}
```

# Fase 1
Scrivi `Esegui[T any](lavori []func() T, lavoratori int) []T`: avvia `lavoratori` goroutine che prendono i lavori da un canale; restituisce i risultati **nell'ordine dei lavori**.

# Test 1
```go
lavori := []func() int{}
for i := 1; i <= 8; i++ {
	n := i
	lavori = append(lavori, func() int { return n * n })
}
eq("risultati in ordine", Esegui(lavori, 3), []int{1, 4, 9, 16, 25, 36, 49, 64})
eq("stringhe", Esegui([]func() string{func() string { return "a" }, func() string { return "b" }}, 2), []string{"a", "b"})
```

# Fase 2
Scrivi `MaxInContemporanea(lavori int, lavoratori int) int`: esegue `lavori` lavori fittizi (ognuno dorme 2 ms) con un pool di `lavoratori` goroutine e restituisce il **massimo numero di lavori eseguiti nello stesso momento**, misurato con un contatore protetto da mutex. Non deve mai superare `lavoratori`.

# Test 2
```go
eq("al massimo 2", MaxInContemporanea(6, 2), 2)
eq("al massimo 1", MaxInContemporanea(3, 1), 1)
```

# Fase 3
Scrivi `EseguiConTimeout[T any](lavori []func() (T, error), ms int) []Risultato[T]`: esegue tutti i lavori in parallelo; per ogni lavoro restituisce un `Risultato` con indice, valore ed errore (quello del lavoro, oppure `errors.New("timeout")` se non finisce entro `ms` millisecondi). I risultati sono ordinati per indice.

# Test 3
```go
veloce := func() (string, error) { return "ok", nil }
rotto := func() (string, error) { return "", errors.New("guasto") }
lento := func() (string, error) { time.Sleep(200 * time.Millisecond); return "tardi", nil }
r := EseguiConTimeout([]func() (string, error){veloce, rotto, lento}, 30)
eq("tre risultati", len(r), 3)
eq("veloce", r[0].Valore, "ok")
check("rotto", r[1].Err != nil && r[1].Err.Error() == "guasto", "il secondo deve avere l'errore 'guasto'")
check("lento", r[2].Err != nil && r[2].Err.Error() == "timeout", "il terzo deve andare in timeout")
eq("indici", []int{r[0].Indice, r[1].Indice, r[2].Indice}, []int{0, 1, 2})
```

# Suggerimenti
1. In `Esegui` crea un canale di indici, avvia i lavoratori con un `for` che legge `for i := range indici { risultati[i] = lavori[i]() }`, invia tutti gli indici, chiudi il canale e aspetta con un `WaitGroup`.
2. In `MaxInContemporanea` ogni lavoro incrementa un contatore `attivi` (con il mutex), aggiorna il massimo, dorme con `time.Sleep(2 * time.Millisecond)` e poi decrementa.
3. In `EseguiConTimeout` avvia una goroutine per lavoro: dentro, esegui il lavoro in un'altra goroutine che scrive su un canale con buffer 1 e usa `select` tra quel canale e `time.After`; salva il `Risultato` nella posizione giusta di una slice.

# Soluzione
```go
package main

import (
	"errors"
	"fmt"
	"sync"
	"time"
)

type Risultato[T any] struct {
	Indice int
	Valore T
	Err    error
}

func Esegui[T any](lavori []func() T, lavoratori int) []T {
	risultati := make([]T, len(lavori))
	indici := make(chan int)
	var wg sync.WaitGroup
	for w := 0; w < lavoratori; w++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for i := range indici {
				risultati[i] = lavori[i]()
			}
		}()
	}
	for i := range lavori {
		indici <- i
	}
	close(indici)
	wg.Wait()
	return risultati
}

func MaxInContemporanea(lavori int, lavoratori int) int {
	var mu sync.Mutex
	attivi, massimo := 0, 0
	compiti := make([]func() int, lavori)
	for i := range compiti {
		compiti[i] = func() int {
			mu.Lock()
			attivi++
			if attivi > massimo {
				massimo = attivi
			}
			mu.Unlock()
			time.Sleep(2 * time.Millisecond)
			mu.Lock()
			attivi--
			mu.Unlock()
			return 0
		}
	}
	Esegui(compiti, lavoratori)
	return massimo
}

func EseguiConTimeout[T any](lavori []func() (T, error), ms int) []Risultato[T] {
	risultati := make([]Risultato[T], len(lavori))
	var wg sync.WaitGroup
	for i, lavoro := range lavori {
		wg.Add(1)
		go func(i int, lavoro func() (T, error)) {
			defer wg.Done()
			fatto := make(chan Risultato[T], 1)
			go func() {
				v, err := lavoro()
				fatto <- Risultato[T]{Indice: i, Valore: v, Err: err}
			}()
			select {
			case r := <-fatto:
				risultati[i] = r
			case <-time.After(time.Duration(ms) * time.Millisecond):
				risultati[i] = Risultato[T]{Indice: i, Err: errors.New("timeout")}
			}
		}(i, lavoro)
	}
	wg.Wait()
	return risultati
}

func main() {
	fmt.Println("pool")
}
```
