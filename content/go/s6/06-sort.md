---
title: "Ordinare: il pacchetto sort"
type: code
xp: 25
---

# Spiegazione
- `sort.Ints(s)` / `sort.Strings(s)` ordinano **sul posto** (modificano la slice)
- `sort.Slice(s, func(i, j int) bool { ... })` ordina con un criterio: la funzione dice se l'elemento i va **prima** del j

```go
parole := []string{"kiwi", "fico", "banana"}
sort.Slice(parole, func(i, j int) bool {
	return len(parole[i]) < len(parole[j])
})
```

# Esempio
```go
n := []int{5, 20, 3}
sort.Ints(n)
fmt.Println(n)
```

# Esercizio
Scrivi `Podio(punteggi []int) []int`: i 3 punteggi più alti dal più alto, **senza modificare** l'originale (copiala prima con `append([]int{}, punteggi...)`).

# Codice
```go
package main

import (
	"fmt"
	"sort"
)

func Podio(punteggi []int) []int {
	// scrivi qui
	return nil
}

func main() {
	fmt.Println(Podio([]int{40, 90, 10, 70}))
}
```

# Test
```go
p := []int{40, 90, 10, 70, 85}
eq("podio", Podio(p), []int{90, 85, 70})
eq("originale intatto", p, []int{40, 90, 10, 70, 85})
```

# Suggerimenti
1. Copia: `c := append([]int{}, punteggi...)`.
2. Ordina decrescente con `c[i] > c[j]` e prendi `c[:3]`.

# Soluzione
```go
package main

import (
	"fmt"
	"sort"
)

func Podio(punteggi []int) []int {
	c := append([]int{}, punteggi...)
	sort.Slice(c, func(i, j int) bool { return c[i] > c[j] })
	return c[:3]
}

func main() {
	fmt.Println(Podio([]int{40, 90, 10, 70}))
}
```
