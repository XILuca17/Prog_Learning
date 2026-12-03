---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti.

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
	fmt.Println("negozio aperto")
}
```

# Fase 1
Scrivi `Totale(prezzo, quantita int) int`.

# Test 1
```go
eq("totale", Totale(12, 5), 60)
```

# Suggerimenti 1
1. `return prezzo * quantita`
2. Tipo di ritorno `int`.

# Fase 2
Scrivi `Resto(pagato, totale int) (int, int)`: restituisce quante monete da 20 e l'avanzo del resto. (Una funzione Go può restituire **due valori**.)

# Test 2
```go
m, a := Resto(100, 60)
eq("monete da 20", m, 2)
eq("avanzo", a, 0)
m, a = Resto(50, 3)
eq("monete 47", m, 2)
eq("avanzo 47", a, 7)
```

# Suggerimenti 2
1. `r := pagato - totale`
2. `return r / 20, r % 20`

# Fase 3
Scrivi `Scontrino(quantita, prezzo int) string` → `5 pozioni x 12 = 60`.

# Test 3
```go
eq("scontrino", Scontrino(5, 12), "5 pozioni x 12 = 60")
```

# Suggerimenti 3
1. Usa `fmt.Sprintf` con tre `%d`.
2. Puoi riusare `Totale`.

# Suggerimenti
1. `return prezzo * quantita`
2. Tipo di ritorno `int`.

# Soluzione
```go
package main

import "fmt"

func Totale(prezzo, quantita int) int {
	return prezzo * quantita
}

func Resto(pagato, totale int) (int, int) {
	r := pagato - totale
	return r / 20, r % 20
}

func Scontrino(quantita, prezzo int) string {
	return fmt.Sprintf("%d pozioni x %d = %d", quantita, prezzo, Totale(prezzo, quantita))
}

func main() {
	fmt.Println(Scontrino(5, 12))
}
```
