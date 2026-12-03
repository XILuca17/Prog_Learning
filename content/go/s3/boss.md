---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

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

// scrivi qui le funzioni

func main() {
	fmt.Println("la torre")
}
```

# Fase 1
Scrivi `Fattoriale(n int) int` con un `for` classico (il fattoriale di 0 è 1).

# Test 1
```go
eq("5!", Fattoriale(5), 120)
eq("0!", Fattoriale(0), 1)
```

# Suggerimenti 1
1. Accumulatore che parte da 1.
2. `for i := 2; i <= n; i++`

# Fase 2
Scrivi `Scale(piani int) int`: quante scale servono se ognuna sale 3 piani (usa `for` come while).

# Test 2
```go
eq("10 piani", Scale(10), 4)
eq("9 piani", Scale(9), 3)
eq("0", Scale(0), 0)
```

# Suggerimenti 2
1. `saliti, n := 0, 0`
2. `for saliti < piani {`

# Fase 3
Scrivi `Quadrato(n int) string`: n righe di n `#` separate da `"\n"` (senza a capo finale).

# Test 3
```go
eq("2", Quadrato(2), "##\n##")
eq("3", Quadrato(3), "###\n###\n###")
eq("0", Quadrato(0), "")
```

# Suggerimenti 3
1. Costruisci la stringa con `s += "#"`.
2. Aggiungi `"\n"` tra le righe, non dopo l'ultima: `if r > 0 { s += "\n" }`.

# Suggerimenti
1. Accumulatore che parte da 1.
2. `for i := 2; i <= n; i++`

# Soluzione
```go
package main

import "fmt"

func Fattoriale(n int) int {
	r := 1
	for i := 2; i <= n; i++ {
		r *= i
	}
	return r
}

func Scale(piani int) int {
	saliti, n := 0, 0
	for saliti < piani {
		saliti += 3
		n++
	}
	return n
}

func Quadrato(n int) string {
	s := ""
	for r := 0; r < n; r++ {
		if r > 0 {
			s += "\n"
		}
		for c := 0; c < n; c++ {
			s += "#"
		}
	}
	return s
}

func main() {
	fmt.Println(Quadrato(3))
}
```
