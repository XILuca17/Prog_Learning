---
title: "Boss: il bibliotecario oscuro"
type: boss
xp: 120
---

# Spiegazione
Il bibliotecario archivia tutto in mappe.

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
	fmt.Println(sort.StringsAreSorted([]string{"a"}))
}
```

# Fase 1
Scrivi `PerIniziale(nomi []string) map[string][]string`: iniziale → nomi con quell'iniziale, nell'ordine originale.

# Test 1
```go
eq("gruppi", PerIniziale([]string{"Ada", "Bob", "Alan"}), map[string][]string{"A": {"Ada", "Alan"}, "B": {"Bob"}})
```

# Suggerimenti 1
1. `g[n[:1]] = append(g[n[:1]], n)`
2. Una slice nil si può usare con `append`.

# Fase 2
Scrivi `PiuFrequente(oggetti []string) string`: il più presente (a parità, il primo in ordine alfabetico).

# Test 2
```go
eq("frequente", PiuFrequente([]string{"b", "a", "b", "a", "c"}), "a")
eq("uno", PiuFrequente([]string{"z"}), "z")
```

# Suggerimenti 2
1. Conta in una mappa, poi scorrila.
2. Aggiorna il migliore se ha più conteggi, o gli stessi ma un nome minore.

# Fase 3
Scrivi `Mancanti(richiesti, posseduti []string) []string`: i richiesti che non possiedi, in ordine alfabetico e senza doppioni.

# Test 3
```go
eq("mancanti", Mancanti([]string{"mappa", "corda", "torcia", "mappa"}, []string{"corda"}), []string{"mappa", "torcia"})
```

# Suggerimenti 3
1. Metti i posseduti in una `map[string]bool`.
2. Usa un'altra mappa per evitare doppioni, poi `sort.Strings`.

# Suggerimenti
1. `g[n[:1]] = append(g[n[:1]], n)`
2. Una slice nil si può usare con `append`.

# Soluzione
```go
package main

import (
	"fmt"
	"sort"
)

func PerIniziale(nomi []string) map[string][]string {
	g := map[string][]string{}
	for _, n := range nomi {
		g[n[:1]] = append(g[n[:1]], n)
	}
	return g
}

func PiuFrequente(oggetti []string) string {
	c := map[string]int{}
	for _, o := range oggetti {
		c[o]++
	}
	best := ""
	for o, n := range c {
		if best == "" || n > c[best] || (n == c[best] && o < best) {
			best = o
		}
	}
	return best
}

func Mancanti(richiesti, posseduti []string) []string {
	ho := map[string]bool{}
	for _, p := range posseduti {
		ho[p] = true
	}
	r := []string{}
	for _, x := range richiesti {
		if !ho[x] {
			ho[x] = true
			r = append(r, x)
		}
	}
	sort.Strings(r)
	return r
}

func main() {
	fmt.Println(PiuFrequente([]string{"b", "a"}))
}
```
