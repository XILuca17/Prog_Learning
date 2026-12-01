---
title: Pipeline con i canali
type: order
xp: 35
---

# Spiegazione
Un pattern classico di Go è la **pipeline**: una catena di goroutine collegate da canali, dove ogni "stadio" riceve dati, li trasforma e li passa al successivo.

```go
func genera(nums ...int) <-chan int {
	out := make(chan int)
	go func() {
		for _, n := range nums {
			out <- n
		}
		close(out)
	}()
	return out
}
```

I tipi `<-chan int` (solo ricezione) e `chan<- int` (solo invio) rendono chiaro chi fa cosa. Ogni stadio **chiude** il suo canale di uscita quando ha finito, così il `range` dello stadio successivo termina.

# Esempio
```go
for v := range quadrati(genera(1, 2, 3)) {
	fmt.Println(v)   // 1, 4, 9
}
```

# Esercizio
Riordina le righe dello stadio `Filtra(in <-chan int, f func(int) bool) <-chan int`, che lascia passare solo i valori per cui `f` è vera.

# Codice
```go
package main

func Filtra(in <-chan int, f func(int) bool) <-chan int {
	out := make(chan int)
	go func() {
		for v := range in {
			if f(v) {
				out <- v
			}
		}
		close(out)
	}()
	return out
}
```

# Test
```go
sorgente := make(chan int)
go func() {
	for i := 1; i <= 10; i++ {
		sorgente <- i
	}
	close(sorgente)
}()
var pari []int
for v := range Filtra(sorgente, func(n int) bool { return n%2 == 0 }) {
	pari = append(pari, v)
}
eq("pari", pari, []int{2, 4, 6, 8, 10})
```

# Suggerimenti
1. Prima si crea il canale di uscita, poi si avvia la goroutine, infine si restituisce il canale.
2. Nella goroutine: il ciclo `for ... range in` con l'`if` dentro; dopo il ciclo si chiude `out`.
3. Le parentesi `}()` chiudono e avviano la goroutine.

# Soluzione
```go
package main

func Filtra(in <-chan int, f func(int) bool) <-chan int {
	out := make(chan int)
	go func() {
		for v := range in {
			if f(v) {
				out <- v
			}
		}
		close(out)
	}()
	return out
}
```
