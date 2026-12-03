---
title: "Scorrere una mappa (e il suo ordine)"
type: code
xp: 25
---

# Spiegazione
`for k, v := range m` scorre chiavi e valori, ma in **ordine casuale**! Per un ordine preciso si raccolgono le chiavi in una slice e si ordinano:

```go
chiavi := []string{}
for k := range m {
	chiavi = append(chiavi, k)
}
sort.Strings(chiavi)
```

# Esempio
```go
voti := map[string]int{"Ada": 9, "Bob": 6}
tot := 0
for _, v := range voti {
	tot += v
}
fmt.Println(tot)
```

# Esercizio
Scrivi `Promossi(voti map[string]int) []string`: i nomi con voto almeno 6, in ordine alfabetico.

# Codice
```go
package main

import (
	"fmt"
	"sort"
)

func Promossi(voti map[string]int) []string {
	// scrivi qui
	return nil
}

func main() {
	fmt.Println(Promossi(map[string]int{"Zoe": 7, "Ada": 6}))
}
```

# Test
```go
eq("promossi", Promossi(map[string]int{"Zoe": 7, "Bob": 5, "Ada": 6, "Cid": 10}), []string{"Ada", "Cid", "Zoe"})
eq("nessuno", Promossi(map[string]int{"Bob": 2}), []string{})
```

# Suggerimenti
1. Raccogli i nomi con `append`.
2. Poi `sort.Strings(r)`.

# Soluzione
```go
package main

import (
	"fmt"
	"sort"
)

func Promossi(voti map[string]int) []string {
	r := []string{}
	for nome, v := range voti {
		if v >= 6 {
			r = append(r, nome)
		}
	}
	sort.Strings(r)
	return r
}

func main() {
	fmt.Println(Promossi(map[string]int{"Zoe": 7, "Ada": 6}))
}
```
