---
title: "Più casi: else if"
type: code
xp: 25
---

# Spiegazione
`else if` aggiunge altri casi, controllati in ordine:

```go
if voto >= 9 {
	return "ottimo"
} else if voto >= 6 {
	return "sufficiente"
}
return "insufficiente"
```

# Esempio
```go
t := 18
if t > 25 {
	fmt.Println("caldo")
} else if t > 15 {
	fmt.Println("mite")
} else {
	fmt.Println("freddo")
}
```

# Esercizio
Completa `Rango(punti int) string`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```go
package main

import "fmt"

func Rango(punti int) string {
	// scrivi qui
	return ""
}

func main() {
	fmt.Println(Rango(75))
}
```

# Test
```go
eq("95", Rango(95), "oro")
eq("70", Rango(70), "argento")
eq("55", Rango(55), "bronzo")
eq("10", Rango(10), "nessuno")
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. L'ultimo `return` copre tutti gli altri casi.

# Soluzione
```go
package main

import "fmt"

func Rango(punti int) string {
	if punti >= 90 {
		return "oro"
	} else if punti >= 70 {
		return "argento"
	} else if punti >= 50 {
		return "bronzo"
	}
	return "nessuno"
}

func main() {
	fmt.Println(Rango(75))
}
```
