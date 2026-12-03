---
title: "Interfacce"
type: code
xp: 25
---

# Spiegazione
Un'**interfaccia** elenca dei metodi. Ogni tipo che li ha la **soddisfa automaticamente**, senza dichiararlo:

```go
type Forma interface {
	Area() float64
}

type Quadrato struct{ Lato float64 }
func (q Quadrato) Area() float64 { return q.Lato * q.Lato }

var f Forma = Quadrato{2}   // va bene: Quadrato ha Area()
```

# Esempio
```go
type Verso interface{ Verso() string }
type Gatto struct{}

func (Gatto) Verso() string { return "miao" }
```

# Esercizio
Data l'interfaccia `Forma`, crea `Cerchio` (`R float64`, area `3.14 * R * R`) e `Rett` (`B, H float64`) che la soddisfano, e scrivi `AreaTotale(forme []Forma) float64`.

# Codice
```go
package main

import "fmt"

type Forma interface {
	Area() float64
}

// scrivi qui Cerchio, Rett e AreaTotale

func main() {
	fmt.Println("forme")
}
```

# Test
```go
eq("cerchio", Cerchio{R: 1}.Area(), 3.14)
eq("totale", AreaTotale([]Forma{Cerchio{R: 10}, Rett{B: 2, H: 3}}), 320.0)
eq("vuoto", AreaTotale(nil), 0.0)
```

# Suggerimenti
1. Ogni tipo ha il suo metodo `Area() float64`.
2. In `AreaTotale` chiami `f.Area()` senza sapere che forma è.

# Soluzione
```go
package main

import "fmt"

type Forma interface {
	Area() float64
}

type Cerchio struct {
	R float64
}

func (c Cerchio) Area() float64 {
	return 3.14 * c.R * c.R
}

type Rett struct {
	B, H float64
}

func (r Rett) Area() float64 {
	return r.B * r.H
}

func AreaTotale(forme []Forma) float64 {
	t := 0.0
	for _, f := range forme {
		t += f.Area()
	}
	return t
}

func main() {
	fmt.Println(AreaTotale([]Forma{Rett{2, 3}}))
}
```
