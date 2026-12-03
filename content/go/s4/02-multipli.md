---
title: "Più valori di ritorno"
type: code
xp: 25
---

# Spiegazione
Una funzione può restituire **più valori**, elencati tra parentesi. Chi chiama li riceve tutti insieme; `_` scarta quelli che non servono:

```go
func DivMod(a, b int) (int, int) {
	return a / b, a % b
}
q, r := DivMod(17, 5)   // 3, 2
_, r = DivMod(9, 4)     // solo il resto
```

# Esempio
```go
func Scambia(a, b string) (string, string) {
	return b, a
}
```

# Esercizio
Scrivi `MinMax(numeri []int) (int, int)` che restituisce il minimo e il massimo (la lista non è vuota). `numeri[0]` è il primo elemento; `for _, n := range numeri` li scorre tutti (lo vedrai meglio con le slice).

# Codice
```go
package main

import "fmt"

func MinMax(numeri []int) (int, int) {
	// scrivi qui
	return 0, 0
}

func main() {
	fmt.Println(MinMax([]int{3, 9, 1}))
}
```

# Test
```go
lo, hi := MinMax([]int{3, 9, 1, 7})
eq("minimo", lo, 1)
eq("massimo", hi, 9)
lo, hi = MinMax([]int{5})
eq("uno solo", lo+hi, 10)
```

# Suggerimenti
1. Parti da `min, max := numeri[0], numeri[0]`.
2. `return min, max`

# Soluzione
```go
package main

import "fmt"

func MinMax(numeri []int) (int, int) {
	min, max := numeri[0], numeri[0]
	for _, n := range numeri {
		if n < min {
			min = n
		}
		if n > max {
			max = n
		}
	}
	return min, max
}

func main() {
	fmt.Println(MinMax([]int{3, 9, 1}))
}
```
