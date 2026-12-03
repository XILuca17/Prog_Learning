---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per funzioni.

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
	fmt.Println("alchimia")
}
```

# Fase 1
Scrivi `Converti(c float64) (f float64, gelo bool)`: i gradi Fahrenheit (C × 9 / 5 + 32) e se la temperatura è sotto zero.

# Test 1
```go
f, g := Converti(37)
eq("37", f, 98.6)
eq("non gelo", g, false)
_, g = Converti(-3)
eq("gelo", g, true)
```

# Suggerimenti 1
1. Ritorni con nome `f` e `gelo`.
2. `f = c*9/5 + 32`

# Fase 2
Scrivi `Media(numeri ...float64) float64` (0 se non ci sono numeri).

# Test 2
```go
eq("tre", Media(1, 2, 6), 3.0)
eq("nessuno", Media(), 0.0)
```

# Suggerimenti 2
1. Controlla `len(numeri) == 0`.
2. Dividi per `float64(len(numeri))`.

# Fase 3
Scrivi `Componi(f, g func(float64) float64) func(float64) float64`: una funzione che applica prima `f` e poi `g`.

# Test 3
```go
piu1 := func(x float64) float64 { return x + 1 }
per10 := func(x float64) float64 { return x * 10 }
eq("componi", Componi(piu1, per10)(2), 30.0)
```

# Suggerimenti 3
1. Restituisci `func(x float64) float64 { ... }`.
2. Dentro: `return g(f(x))`.

# Suggerimenti
1. Ritorni con nome `f` e `gelo`.
2. `f = c*9/5 + 32`

# Soluzione
```go
package main

import "fmt"

func Converti(c float64) (f float64, gelo bool) {
	f = c*9/5 + 32
	gelo = c < 0
	return
}

func Media(numeri ...float64) float64 {
	if len(numeri) == 0 {
		return 0
	}
	t := 0.0
	for _, n := range numeri {
		t += n
	}
	return t / float64(len(numeri))
}

func Componi(f, g func(float64) float64) func(float64) float64 {
	return func(x float64) float64 {
		return g(f(x))
	}
}

func main() {
	fmt.Println(Media(1, 2, 6))
}
```
