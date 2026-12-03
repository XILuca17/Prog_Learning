---
title: "Accumulare un risultato"
type: code
xp: 25
---

# Spiegazione
Un **accumulatore** è una variabile che parte da un valore iniziale e si aggiorna a ogni giro:

```go
totale := 0
for i := 1; i <= 3; i++ {
	totale += i
}
// totale vale 6
```

# Esempio
```go
prodotto := 1
for i := 1; i <= 4; i++ {
	prodotto *= i
}
fmt.Println(prodotto)
```

# Esercizio
Completa `SommaPari(n int) int`: la somma dei numeri pari da 2 a n (usa un passo `i += 2`).

# Codice
```go
package main

import "fmt"

func SommaPari(n int) int {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(SommaPari(10))
}
```

# Test
```go
eq("fino a 10", SommaPari(10), 30)
eq("fino a 7", SommaPari(7), 12)
eq("fino a 1", SommaPari(1), 0)
```

# Suggerimenti
1. Parti da `totale := 0` e da `i := 2`.
2. Il passo è `i += 2`.

# Soluzione
```go
package main

import "fmt"

func SommaPari(n int) int {
	totale := 0
	for i := 2; i <= n; i += 2 {
		totale += i
	}
	return totale
}

func main() {
	fmt.Println(SommaPari(10))
}
```
