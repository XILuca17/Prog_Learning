---
title: "Metodi"
type: code
xp: 25
---

# Spiegazione
Un **metodo** è una funzione legata a un tipo: il **ricevitore** si scrive prima del nome.

```go
func (e Eroe) Descrivi() string {
	return fmt.Sprintf("%s (%d PV)", e.Nome, e.Vita)
}
ada.Descrivi()
```

# Esempio
```go
type Rettangolo struct{ B, H int }

func (r Rettangolo) Area() int { return r.B * r.H }
```

# Esercizio
Data la struct `Rettangolo`, scrivi i metodi `Area() int`, `Perimetro() int` e `Quadrato() bool` (vero se i lati sono uguali).

# Codice
```go
package main

import "fmt"

type Rettangolo struct {
	B, H int
}

// scrivi qui i metodi

func main() {
	fmt.Println(Rettangolo{3, 4})
}
```

# Test
```go
r := Rettangolo{B: 3, H: 4}
eq("area", r.Area(), 12)
eq("perimetro", r.Perimetro(), 14)
eq("non quadrato", r.Quadrato(), false)
eq("quadrato", Rettangolo{B: 2, H: 2}.Quadrato(), true)
```

# Suggerimenti
1. `func (r Rettangolo) Area() int {`
2. Dentro il metodo usi `r.B` e `r.H`.

# Soluzione
```go
package main

import "fmt"

type Rettangolo struct {
	B, H int
}

func (r Rettangolo) Area() int {
	return r.B * r.H
}

func (r Rettangolo) Perimetro() int {
	return 2 * (r.B + r.H)
}

func (r Rettangolo) Quadrato() bool {
	return r.B == r.H
}

func main() {
	fmt.Println(Rettangolo{3, 4}.Area())
}
```
