---
title: "Variabili: var e :="
type: code
xp: 25
---

# Spiegazione
Una variabile si dichiara con `var` (indicando il tipo) oppure, più spesso, con `:=` che **deduce** il tipo:

```go
var vite int = 3
oro := 50       // int
nome := "Ada"   // string
oro += 10
```

`:=` si usa solo la prima volta; poi si assegna con `=`.

# Esempio
```go
monete := 10
monete = monete * 3
fmt.Println(monete)
```

# Esercizio
Crea `monete := 20`, poi **aggiungi 15** e **raddoppia**, e stampa il risultato.

# Codice
```go
package main

import "fmt"

func main() {
	// scrivi qui
}
```

# Test
```go
check("stampa 70", OUTPUT == "70\n", "atteso: 70")
```

# Suggerimenti
1. `monete += 15` e poi `monete *= 2`.
2. Alla fine `fmt.Println(monete)`.

# Soluzione
```go
package main

import "fmt"

func main() {
	monete := 20
	monete += 15
	monete *= 2
	fmt.Println(monete)
}
```
