---
title: "Boss: il quartiermastro"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro gestisce l'inventario della nave.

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

import (
	"fmt"
	"sort"
)

// scrivi qui le funzioni

func main() {
	fmt.Println(sort.IntsAreSorted([]int{1, 2}))
}
```

# Fase 1
Scrivi `AggiungiUnico(lista []string, oggetto string) []string`: aggiunge l'oggetto solo se non c'è già.

# Test 1
```go
eq("aggiunto", AggiungiUnico([]string{"a"}, "b"), []string{"a", "b"})
eq("doppione", AggiungiUnico([]string{"a"}, "a"), []string{"a"})
```

# Suggerimenti 1
1. Scorri con `range` e restituisci subito `lista` se lo trovi.
2. Altrimenti `return append(lista, oggetto)`.

# Fase 2
Scrivi `Togli(lista []string, i int) []string`: una **nuova** slice senza l'elemento in posizione i.

# Test 2
```go
o := []string{"a", "b", "c"}
eq("togli 1", Togli(o, 1), []string{"a", "c"})
eq("originale", o, []string{"a", "b", "c"})
```

# Suggerimenti 2
1. Parti da una slice nuova.
2. `append(append(r, lista[:i]...), lista[i+1:]...)`

# Fase 3
Scrivi `PerLunghezza(parole []string) []string`: una copia ordinata per lunghezza e, a parità, in ordine alfabetico.

# Test 3
```go
eq("ordinate", PerLunghezza([]string{"orco", "re", "elfo", "su"}), []string{"re", "su", "elfo", "orco"})
```

# Suggerimenti 3
1. Copia con `append([]string{}, parole...)`.
2. Nel `sort.Slice`: se le lunghezze sono diverse confrontale, altrimenti `c[i] < c[j]`.

# Suggerimenti
1. Scorri con `range` e restituisci subito `lista` se lo trovi.
2. Altrimenti `return append(lista, oggetto)`.

# Soluzione
```go
package main

import (
	"fmt"
	"sort"
)

func AggiungiUnico(lista []string, oggetto string) []string {
	for _, x := range lista {
		if x == oggetto {
			return lista
		}
	}
	return append(lista, oggetto)
}

func Togli(lista []string, i int) []string {
	r := []string{}
	r = append(r, lista[:i]...)
	return append(r, lista[i+1:]...)
}

func PerLunghezza(parole []string) []string {
	c := append([]string{}, parole...)
	sort.Slice(c, func(i, j int) bool {
		if len(c[i]) != len(c[j]) {
			return len(c[i]) < len(c[j])
		}
		return c[i] < c[j]
	})
	return c
}

func main() {
	fmt.Println(PerLunghezza([]string{"orco", "re"}))
}
```
