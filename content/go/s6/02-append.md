---
title: "Aggiungere: append"
type: code
xp: 25
---

# Spiegazione
`append` aggiunge elementi in fondo e **restituisce** la slice aggiornata: va sempre riassegnata.

```go
var lista []int          // vuota (nil)
lista = append(lista, 1)
lista = append(lista, 2, 3)
altra := []int{9}
lista = append(lista, altra...)
```

# Esempio
```go
p := []int{1, 2}
p = append(p, 3)
fmt.Println(p, len(p))
```

# Esercizio
Scrivi `Pari(numeri []int) []int`: una nuova slice con solo i numeri pari.

# Codice
```go
package main

import "fmt"

func Pari(numeri []int) []int {
	// scrivi qui
	return nil
}

func main() {
	fmt.Println(Pari([]int{1, 2, 3, 4}))
}
```

# Test
```go
eq("pari", Pari([]int{1, 2, 3, 4, 6}), []int{2, 4, 6})
eq("nessuno", Pari([]int{1, 3}), []int{})
```

# Suggerimenti
1. Parti da `r := []int{}`.
2. `r = append(r, n)`: ricorda di riassegnare!

# Soluzione
```go
package main

import "fmt"

func Pari(numeri []int) []int {
	r := []int{}
	for _, n := range numeri {
		if n%2 == 0 {
			r = append(r, n)
		}
	}
	return r
}

func main() {
	fmt.Println(Pari([]int{1, 2, 3, 4}))
}
```
