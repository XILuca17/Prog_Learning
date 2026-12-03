---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le regole.

# Esempio
```go
package main

import "fmt"

func main() {
	// scrivi qui
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```go
package main

import "fmt"

// scrivi qui le funzioni

func main() {
	fmt.Println("il ponte")
}
```

# Fase 1
Scrivi `Pedaggio(eta int) int` con uno `switch` senza valore: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.

# Test 1
```go
eq("bambino", Pedaggio(6), 0)
eq("adulto", Pedaggio(30), 5)
eq("10 anni", Pedaggio(10), 5)
eq("anziano", Pedaggio(70), 2)
```

# Suggerimenti 1
1. `switch { case eta < 10: ...`
2. Il caso `default` dà 5.

# Fase 2
Scrivi `PuoPassare(eta, monete int) bool`: vero se le monete bastano.

# Test 2
```go
eq("bastano", PuoPassare(30, 5), true)
eq("non bastano", PuoPassare(30, 4), false)
```

# Suggerimenti 2
1. `return monete >= Pedaggio(eta)`
2. Riusa `Pedaggio`.

# Fase 3
Scrivi `Messaggio(eta, monete int) string`: `"Passa pure"` oppure `"Ti mancano N monete"` (usa un `if` con inizializzazione per calcolare quante ne mancano).

# Test 3
```go
eq("passa", Messaggio(30, 9), "Passa pure")
eq("mancano", Messaggio(30, 2), "Ti mancano 3 monete")
```

# Suggerimenti 3
1. `if manca := Pedaggio(eta) - monete; manca > 0 {`
2. `fmt.Sprintf("Ti mancano %d monete", manca)`

# Suggerimenti
1. `switch { case eta < 10: ...`
2. Il caso `default` dà 5.

# Soluzione
```go
package main

import "fmt"

func Pedaggio(eta int) int {
	switch {
	case eta < 10:
		return 0
	case eta >= 65:
		return 2
	default:
		return 5
	}
}

func PuoPassare(eta, monete int) bool {
	return monete >= Pedaggio(eta)
}

func Messaggio(eta, monete int) string {
	if manca := Pedaggio(eta) - monete; manca > 0 {
		return fmt.Sprintf("Ti mancano %d monete", manca)
	}
	return "Passa pure"
}

func main() {
	fmt.Println(Messaggio(30, 2))
}
```
