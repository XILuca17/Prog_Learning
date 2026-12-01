---
title: Canali
type: predict
xp: 30
---

# Spiegazione
"Non comunicare condividendo la memoria; condividi la memoria comunicando." I **canali** sono tubi attraverso cui le goroutine si passano valori:

```go
ch := make(chan int)        // canale senza buffer
go func() { ch <- 42 }()    // invia (si blocca finché qualcuno riceve)
v := <-ch                   // riceve
```

- `make(chan int, 3)`: canale con **buffer** da 3, l'invio non si blocca finché c'è posto
- `close(ch)`: chi invia segnala che non arriverà altro
- `for v := range ch`: riceve finché il canale non viene chiuso
- `v, ok := <-ch`: `ok` è `false` se il canale è chiuso e vuoto

# Esempio
```go
risultati := make(chan string, 2)
go func() { risultati <- "uno" }()
go func() { risultati <- "due" }()
fmt.Println(len(<-risultati) + len(<-risultati))   // 6
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```go
package main

import "fmt"

func produci(n int, ch chan<- int) {
	for i := 1; i <= n; i++ {
		ch <- i * 10
	}
	close(ch)
}

func main() {
	ch := make(chan int)
	go produci(3, ch)
	somma := 0
	for v := range ch {
		somma += v
		fmt.Print(v, " ")
	}
	fmt.Println()
	fmt.Println("somma", somma)

	buf := make(chan string, 2)
	buf <- "a"
	buf <- "b"
	fmt.Println(len(buf), cap(buf))
	close(buf)
	x, ok := <-buf
	y, ok2 := <-buf
	z, ok3 := <-buf
	fmt.Println(x, ok, y, ok2, z == "", ok3)
}
```

# Suggerimenti
1. `produci` invia 10, 20, 30 e poi chiude il canale: il `range` termina.
2. Un canale con buffer 2 dopo due invii contiene 2 elementi su una capacità di 2.
3. Da un canale chiuso si possono ancora ricevere i valori rimasti; poi si riceve il valore zero (`""`) con `ok` falso.

# Soluzione
```
10 20 30 
somma 60
2 2
a true b true true false
```
