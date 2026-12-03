---
title: "Slice già pronte: make"
type: code
xp: 25
---

# Spiegazione
`make([]T, n)` crea una slice di n elementi con il **valore zero** (0, `""`, `false`). Utile quando sai già quanti elementi servono:

```go
quadrati := make([]int, 5)
for i := range quadrati {
	quadrati[i] = i * i
}
```

Una slice di slice è una **griglia**: `[][]int`.

# Esempio
```go
g := make([]bool, 3)
g[1] = true
fmt.Println(g)
```

# Esercizio
Scrivi `Griglia(righe, colonne int) [][]int` dove ogni cella vale `riga * colonne + colonna` (con `make`).

# Codice
```go
package main

import "fmt"

func Griglia(righe, colonne int) [][]int {
	// scrivi qui
	return nil
}

func main() {
	fmt.Println(Griglia(2, 3))
}
```

# Test
```go
eq("2x3", Griglia(2, 3), [][]int{{0, 1, 2}, {3, 4, 5}})
eq("righe", len(Griglia(4, 1)), 4)
```

# Suggerimenti
1. `g := make([][]int, righe)` e poi ogni riga `make([]int, colonne)`.
2. `g[r][c] = r*colonne + c`

# Soluzione
```go
package main

import "fmt"

func Griglia(righe, colonne int) [][]int {
	g := make([][]int, righe)
	for r := range g {
		g[r] = make([]int, colonne)
		for c := range g[r] {
			g[r][c] = r*colonne + c
		}
	}
	return g
}

func main() {
	fmt.Println(Griglia(2, 3))
}
```
