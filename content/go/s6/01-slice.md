---
title: "Array e slice"
type: code
xp: 25
---

# Spiegazione
Un **array** ha una lunghezza fissa che fa parte del tipo (`[3]int`). Quasi sempre però si usano le **slice**, che possono crescere:

```go
zaino := []string{"spada", "pozione", "mappa"}
zaino[0]          // "spada"
zaino[len(zaino)-1]  // "mappa"
len(zaino)        // 3
zaino[1] = "scudo"
```

# Esempio
```go
numeri := []int{4, 8, 15}
fmt.Println(numeri[1], len(numeri))
```

# Esercizio
Scrivi `Ultimo(lista []string) string`: l'ultimo elemento, oppure `""` se la slice è vuota.

# Codice
```go
package main

import "fmt"

func Ultimo(lista []string) string {
	// scrivi qui
	return "?"
}

func main() {
	fmt.Println(Ultimo([]string{"a", "b"}))
}
```

# Test
```go
eq("pianeti", Ultimo([]string{"Mercurio", "Venere", "Terra"}), "Terra")
eq("vuota", Ultimo(nil), "")
```

# Suggerimenti
1. Controlla `len(lista) == 0`.
2. L'ultimo è `lista[len(lista)-1]`.

# Soluzione
```go
package main

import "fmt"

func Ultimo(lista []string) string {
	if len(lista) == 0 {
		return ""
	}
	return lista[len(lista)-1]
}

func main() {
	fmt.Println(Ultimo([]string{"a", "b"}))
}
```
