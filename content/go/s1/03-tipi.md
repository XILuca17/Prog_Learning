---
title: "Tipi e conversioni"
type: code
xp: 25
---

# Spiegazione
Go è **tipizzato**: `int` (interi), `float64` (con la virgola), `string`, `bool`. Tra due `int`, `/` è una divisione **intera**; per avere i decimali bisogna **convertire**:

```go
a, b := 7, 2
fmt.Println(a / b)                     // 3
fmt.Println(a % b)                     // 1 (resto)
fmt.Println(float64(a) / float64(b))   // 3.5
```

Go non mescola mai tipi diversi da solo: `int + float64` è un errore.

# Esempio
```go
minuti := 135
fmt.Println(minuti/60, "ore e", minuti%60, "minuti")
```

# Esercizio
Completa `Media(a, b int) float64`: la media **con la virgola** di due interi.

# Codice
```go
package main

import "fmt"

func Media(a, b int) float64 {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(Media(3, 4))
}
```

# Test
```go
eq("3 e 4", Media(3, 4), 3.5)
eq("2 e 4", Media(2, 4), 3.0)
```

# Suggerimenti
1. Converti la somma: `float64(a+b)`.
2. Poi dividi per 2.

# Soluzione
```go
package main

import "fmt"

func Media(a, b int) float64 {
	return float64(a+b) / 2
}

func main() {
	fmt.Println(Media(3, 4))
}
```
