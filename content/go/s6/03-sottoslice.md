---
title: "Pezzi di slice"
type: code
xp: 25
---

# Spiegazione
Come con le stringhe, `s[a:b]` prende un pezzo. Attenzione: il pezzo **condivide** la memoria con l'originale (modificarlo modifica anche l'altra!).

```go
n := []int{10, 20, 30, 40}
n[1:3]   // [20 30]
n[:2]    // [10 20]
n[2:]    // [30 40]
```

# Esempio
```go
n := []int{1, 2, 3, 4, 5}
fmt.Println(n[:2], n[3:])
```

# Esercizio
Scrivi `Ruota(s []int, k int) []int`: sposta i primi k elementi in fondo (`[1 2 3 4]` con k=1 → `[2 3 4 1]`). Crea una **nuova** slice con `append`.

# Codice
```go
package main

import "fmt"

func Ruota(s []int, k int) []int {
	// scrivi qui
	return nil
}

func main() {
	fmt.Println(Ruota([]int{1, 2, 3, 4}, 1))
}
```

# Test
```go
o := []int{1, 2, 3, 4}
eq("ruota 1", Ruota(o, 1), []int{2, 3, 4, 1})
eq("ruota 3", Ruota(o, 3), []int{4, 1, 2, 3})
eq("originale intatto", o, []int{1, 2, 3, 4})
```

# Suggerimenti
1. Prima `s[k:]`, poi `s[:k]`.
2. Parti da una slice nuova: `r := []int{}`.

# Soluzione
```go
package main

import "fmt"

func Ruota(s []int, k int) []int {
	r := []int{}
	r = append(r, s[k:]...)
	return append(r, s[:k]...)
}

func main() {
	fmt.Println(Ruota([]int{1, 2, 3, 4}, 1))
}
```
