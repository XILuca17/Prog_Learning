---
title: "Testo formattato: Printf e Sprintf"
type: code
xp: 25
---

# Spiegazione
`fmt.Printf` stampa usando dei **segnaposto**; `fmt.Sprintf` fa lo stesso ma **restituisce** la stringa:

| | |
|---|---|
| `%d` | intero |
| `%s` | stringa |
| `%.2f` | decimale con 2 cifre |
| `%v` | qualsiasi valore |

```go
s := fmt.Sprintf("%s ha %d anni", "Ada", 36)
fmt.Printf("Prezzo: %.2f\n", 3.5)   // Printf non va a capo da solo
```

# Esempio
```go
fmt.Printf("%s è al livello %d\n", "Luna", 4)
```

# Esercizio
Completa `Scheda(nome string, livello int, oro float64) string` che restituisce ad esempio `Luna lv4 - 12.50 oro`.

# Codice
```go
package main

import "fmt"

func Scheda(nome string, livello int, oro float64) string {
	// scrivi qui
	return ""
}

func main() {
	fmt.Println(Scheda("Luna", 4, 12.5))
}
```

# Test
```go
eq("Luna", Scheda("Luna", 4, 12.5), "Luna lv4 - 12.50 oro")
eq("Bob", Scheda("Bob", 10, 3), "Bob lv10 - 3.00 oro")
```

# Suggerimenti
1. `fmt.Sprintf("%s lv%d - %.2f oro", ...)`
2. `%.2f` mostra sempre due decimali.

# Soluzione
```go
package main

import "fmt"

func Scheda(nome string, livello int, oro float64) string {
	return fmt.Sprintf("%s lv%d - %.2f oro", nome, livello, oro)
}

func main() {
	fmt.Println(Scheda("Luna", 4, 12.5))
}
```
