---
title: "Struct: dati insieme"
type: code
xp: 25
---

# Spiegazione
Una **struct** raggruppa campi con nome. Si dichiara con `type` e si crea con un letterale:

```go
type Eroe struct {
	Nome string
	Vita int
}

ada := Eroe{Nome: "Ada", Vita: 100}
ada.Vita -= 10
fmt.Println(ada.Nome)
```

I campi non indicati prendono il valore zero.

# Esempio
```go
type Punto struct {
	X, Y int
}

p := Punto{X: 3, Y: 4}
fmt.Println(p.X + p.Y)
```

# Esercizio
Dichiara la struct `Pozione` con i campi `Nome string` e `Potenza int`, e scrivi `Piu(a, b Pozione) Pozione` che restituisce la pozione più potente (a parità, `a`).

# Codice
```go
package main

import "fmt"

// scrivi qui la struct Pozione e la funzione Piu

func main() {
	fmt.Println("pozioni")
}
```

# Test
```go
a := Pozione{Nome: "cura", Potenza: 20}
b := Pozione{Nome: "forza", Potenza: 30}
eq("più forte", Piu(a, b).Nome, "forza")
eq("parità", Piu(a, Pozione{Nome: "x", Potenza: 20}).Nome, "cura")
```

# Suggerimenti
1. `type Pozione struct { Nome string; Potenza int }` (su righe diverse).
2. Confronta `b.Potenza > a.Potenza`.

# Soluzione
```go
package main

import "fmt"

type Pozione struct {
	Nome    string
	Potenza int
}

func Piu(a, b Pozione) Pozione {
	if b.Potenza > a.Potenza {
		return b
	}
	return a
}

func main() {
	fmt.Println(Piu(Pozione{"cura", 20}, Pozione{"forza", 30}))
}
```
