---
title: "if con inizializzazione"
type: code
xp: 25
---

# Spiegazione
L'`if` di Go può **dichiarare una variabile** prima della condizione, separata da `;`. La variabile esiste solo dentro l'`if`/`else`:

```go
if resto := n % 2; resto == 0 {
	fmt.Println("pari")
} else {
	fmt.Println("resto", resto)
}
```

Si usa moltissimo con le mappe e gli errori, come vedrai.

# Esempio
```go
if d := 10 - 3; d > 5 {
	fmt.Println("distanza grande:", d)
}
```

# Esercizio
Completa `Bonus(punti, soglia int) int`: usando un `if` con inizializzazione calcola `extra := punti - soglia`; se è positivo restituisci `extra * 2`, altrimenti 0.

# Codice
```go
package main

import "fmt"

func Bonus(punti, soglia int) int {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(Bonus(120, 100))
}
```

# Test
```go
eq("sopra soglia", Bonus(120, 100), 40)
eq("sotto", Bonus(80, 100), 0)
eq("uguale", Bonus(100, 100), 0)
```

# Suggerimenti
1. `if extra := punti - soglia; extra > 0 {`
2. Dopo l'`if`, `return 0`.

# Soluzione
```go
package main

import "fmt"

func Bonus(punti, soglia int) int {
	if extra := punti - soglia; extra > 0 {
		return extra * 2
	}
	return 0
}

func main() {
	fmt.Println(Bonus(120, 100))
}
```
