---
title: "Scegliere tra tanti: switch"
type: code
xp: 25
---

# Spiegazione
`switch` confronta un valore con vari casi. In Go **non serve** `break`: si esegue solo il caso giusto.

```go
switch giorno {
case 6, 7:
	return "weekend"
case 1:
	return "lunedì"
default:
	return "feriale"
}
```

Uno `switch` senza valore funziona come una catena di `if`: `switch { case x > 10: ... }`.

# Esempio
```go
voto := 7
switch {
case voto >= 9:
	fmt.Println("ottimo")
case voto >= 6:
	fmt.Println("buono")
default:
	fmt.Println("da rifare")
}
```

# Esercizio
Completa `Valore(rarita string) int` con `switch`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.

# Codice
```go
package main

import "fmt"

func Valore(rarita string) int {
	// scrivi qui
	return -1
}

func main() {
	fmt.Println(Valore("raro"))
}
```

# Test
```go
eq("comune", Valore("comune"), 1)
eq("raro", Valore("raro"), 5)
eq("leggendario", Valore("leggendario"), 20)
eq("altro", Valore("boh"), 0)
```

# Suggerimenti
1. `switch rarita {` con un `case` per valore.
2. Due valori nello stesso `case` separati da virgola.

# Soluzione
```go
package main

import "fmt"

func Valore(rarita string) int {
	switch rarita {
	case "comune":
		return 1
	case "raro":
		return 5
	case "epico", "leggendario":
		return 20
	default:
		return 0
	}
}

func main() {
	fmt.Println(Valore("raro"))
}
```
