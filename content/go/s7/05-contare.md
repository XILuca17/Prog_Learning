---
title: "Contare con una mappa"
type: code
xp: 25
---

# Spiegazione
Visto che le chiavi mancanti valgono 0, contare è facilissimo:

```go
conta := map[string]int{}
for _, p := range parole {
	conta[p]++
}
```

I valori possono essere anche slice: `map[string][]string` raggruppa.

# Esempio
```go
c := map[rune]int{}
for _, r := range "mamma" {
	c[r]++
}
fmt.Println(c['m'], c['a'])
```

# Esercizio
Scrivi `ContaParole(frase string) map[string]int`: parola (minuscola) → quante volte compare.

# Codice
```go
package main

import (
	"fmt"
	"strings"
)

func ContaParole(frase string) map[string]int {
	// scrivi qui
	return nil
}

func main() {
	fmt.Println(ContaParole("il gatto e il topo"))
}
```

# Test
```go
eq("conteggi", ContaParole("Il gatto e il topo"), map[string]int{"il": 2, "gatto": 1, "e": 1, "topo": 1})
```

# Suggerimenti
1. `c := map[string]int{}`
2. Per ogni parola `c[p]++`.

# Soluzione
```go
package main

import (
	"fmt"
	"strings"
)

func ContaParole(frase string) map[string]int {
	c := map[string]int{}
	for _, p := range strings.Fields(strings.ToLower(frase)) {
		c[p]++
	}
	return c
}

func main() {
	fmt.Println(ContaParole("il gatto e il topo"))
}
```
