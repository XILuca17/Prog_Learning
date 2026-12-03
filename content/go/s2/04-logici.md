---
title: "Combinare condizioni"
type: code
xp: 25
---

# Spiegazione
`&&` (e), `||` (o), `!` (non):

```go
if eta >= 12 && biglietto { ... }
if !piove { ... }
```

# Esempio
```go
pioggia := false
fmt.Println(!pioggia, true && pioggia, true || pioggia)
```

# Esercizio
Completa `PuoEntrare(eta int, biglietto bool) bool`: vero se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65.

# Codice
```go
package main

import "fmt"

func PuoEntrare(eta int, biglietto bool) bool {
	// scrivi qui
	return false
}

func main() {
	fmt.Println(PuoEntrare(14, true))
}
```

# Test
```go
eq("ragazzo con biglietto", PuoEntrare(14, true), true)
eq("ragazzo senza", PuoEntrare(14, false), false)
eq("bambino", PuoEntrare(8, true), false)
eq("anziano", PuoEntrare(70, false), true)
```

# Suggerimenti
1. Due casi uniti da `||`.
2. Puoi restituire direttamente l'espressione.

# Soluzione
```go
package main

import "fmt"

func PuoEntrare(eta int, biglietto bool) bool {
	return (eta >= 12 && biglietto) || eta >= 65
}

func main() {
	fmt.Println(PuoEntrare(14, true))
}
```
