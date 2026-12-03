---
title: "Uscire: for infinito e break"
type: code
xp: 25
---

# Spiegazione
`for { ... }` senza condizione ripete **per sempre**: si esce con `break` (o con `return`).

```go
n := 0
for {
	n++
	if n*n > 50 {
		break
	}
}
```

# Esempio
```go
tentativi := 0
for {
	tentativi++
	if tentativi == 3 {
		break
	}
}
fmt.Println(tentativi)
```

# Esercizio
Completa `PrimaPotenzaOltre(limite int) int`: la prima potenza di 2 (1, 2, 4, 8…) **strettamente maggiore** del limite, con un `for` infinito e `break`.

# Codice
```go
package main

import "fmt"

func PrimaPotenzaOltre(limite int) int {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(PrimaPotenzaOltre(100))
}
```

# Test
```go
eq("100", PrimaPotenzaOltre(100), 128)
eq("8", PrimaPotenzaOltre(8), 16)
eq("0", PrimaPotenzaOltre(0), 1)
```

# Suggerimenti
1. Parti da `p := 1`.
2. Controlla `p > limite` prima di raddoppiare.

# Soluzione
```go
package main

import "fmt"

func PrimaPotenzaOltre(limite int) int {
	p := 1
	for {
		if p > limite {
			break
		}
		p *= 2
	}
	return p
}

func main() {
	fmt.Println(PrimaPotenzaOltre(100))
}
```
