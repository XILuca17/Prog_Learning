---
title: "Vero o falso"
type: code
xp: 25
---

# Spiegazione
I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `bool`: `true` o `false`.

```go
vite := 0
sconfitto := vite == 0   // true
```

# Esempio
```go
fmt.Println(5 > 3, "a" == "b")
```

# Esercizio
Completa `Sconfitto(vite int) bool`: vero se le vite sono 0 o meno.

# Codice
```go
package main

import "fmt"

func Sconfitto(vite int) bool {
	// scrivi qui
	return false
}

func main() {
	fmt.Println(Sconfitto(0))
}
```

# Test
```go
eq("0 vite", Sconfitto(0), true)
eq("3 vite", Sconfitto(3), false)
eq("-1", Sconfitto(-1), true)
```

# Suggerimenti
1. `return vite <= 0`
2. Il confronto stesso è il valore.

# Soluzione
```go
package main

import "fmt"

func Sconfitto(vite int) bool {
	return vite <= 0
}

func main() {
	fmt.Println(Sconfitto(0))
}
```
