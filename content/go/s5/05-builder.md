---
title: "Costruire testo: strings.Builder"
type: code
xp: 25
---

# Spiegazione
Unire stringhe con `+` in un ciclo crea ogni volta una stringa nuova. `strings.Builder` è il modo efficiente:

```go
var b strings.Builder
for i := 0; i < 3; i++ {
	b.WriteString("ab")
}
b.WriteRune('!')
s := b.String()   // "ababab!"
```

# Esempio
```go
var b strings.Builder
b.WriteString("ciao")
b.WriteRune('!')
fmt.Println(b.String())
```

# Esercizio
Scrivi `Rovescia(s string) string` che rovescia una stringa **anche con le lettere accentate**: converti in `[]rune`, poi scorri dall'ultima con un `strings.Builder`.

# Codice
```go
package main

import (
	"fmt"
	"strings"
)

func Rovescia(s string) string {
	// scrivi qui
	return ""
}

func main() {
	fmt.Println(Rovescia("città"))
}
```

# Test
```go
eq("città", Rovescia("città"), "àttic")
eq("pixel", Rovescia("pixel"), "lexip")
eq("vuota", Rovescia(""), "")
```

# Suggerimenti
1. `r := []rune(s)`
2. `for i := len(r) - 1; i >= 0; i--` con `b.WriteRune(r[i])`.

# Soluzione
```go
package main

import (
	"fmt"
	"strings"
)

func Rovescia(s string) string {
	r := []rune(s)
	var b strings.Builder
	for i := len(r) - 1; i >= 0; i-- {
		b.WriteRune(r[i])
	}
	return b.String()
}

func main() {
	fmt.Println(Rovescia("città"))
}
```
