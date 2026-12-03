---
title: "Costanti"
type: code
xp: 25
---

# Spiegazione
Le **costanti** si dichiarano con `const` e non possono cambiare. Spesso stanno fuori dalle funzioni:

```go
const VitaMassima = 100
const Pi = 3.14159
```

# Esempio
```go
const Giorni = 7
fmt.Println(Giorni * 4, "giorni in 4 settimane")
```

# Esercizio
Dichiara la costante `SecondiInUnOra` (3600) e completa `Secondi(ore, minuti int) int` usandola.

# Codice
```go
package main

import "fmt"

func Secondi(ore, minuti int) int {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(Secondi(1, 30))
}
```

# Test
```go
eq("costante", SecondiInUnOra, 3600)
eq("1h30", Secondi(1, 30), 5400)
eq("0h1", Secondi(0, 1), 60)
```

# Suggerimenti
1. `const SecondiInUnOra = 3600` fuori da tutte le funzioni.
2. Un minuto sono 60 secondi.

# Soluzione
```go
package main

import "fmt"

const SecondiInUnOra = 3600

func Secondi(ore, minuti int) int {
	return ore*SecondiInUnOra + minuti*60
}

func main() {
	fmt.Println(Secondi(1, 30))
}
```
