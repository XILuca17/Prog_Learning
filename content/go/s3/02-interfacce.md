---
title: Interfacce implicite
type: code
xp: 30
---

# Spiegazione
In Go un'**interfaccia** è un insieme di metodi. Un tipo la implementa **automaticamente** se ha quei metodi: non serve scrivere `implements`.

```go
type Forma interface {
	Area() float64
	Perimetro() float64
}

type Quadrato struct{ Lato float64 }

func (q Quadrato) Area() float64      { return q.Lato * q.Lato }
func (q Quadrato) Perimetro() float64 { return 4 * q.Lato }
// ora Quadrato È una Forma
```

Le interfacce piccole sono le più potenti: la libreria standard è piena di interfacce con un solo metodo, come `fmt.Stringer` (`String() string`) e `io.Reader`.

L'interfaccia vuota `any` (o `interface{}`) accetta qualsiasi valore.

# Esempio
```go
func Totale(forme []Forma) float64 {
	t := 0.0
	for _, f := range forme {
		t += f.Area()
	}
	return t
}
```

# Esercizio
Definisci l'interfaccia `Forma` (con `Area() float64` e `Nome() string`), i tipi `Rettangolo` (campi `B`, `H`) e `Cerchio` (campo `R`, area con `math.Pi`) che la implementano, e la funzione `PiuGrande(forme []Forma) string` che restituisce il nome della forma con l'area maggiore (`""` se la lista è vuota).

# Codice
```go
package main

import (
	"fmt"
	"math"
)

// scrivi qui

func main() {
	fmt.Println(PiuGrande([]Forma{Rettangolo{2, 3}, Cerchio{1}}))
}
```

# Test
```go
var f Forma = Rettangolo{2, 5}
eq("area rettangolo", f.Area(), 10.0)
eq("nome", f.Nome(), "rettangolo")
eq("area cerchio", math.Round(Cerchio{2}.Area()*100)/100, 12.57)
eq("più grande", PiuGrande([]Forma{Rettangolo{2, 3}, Cerchio{2}, Rettangolo{1, 1}}), "cerchio")
eq("vuota", PiuGrande(nil), "")
```

# Suggerimenti
1. `type Forma interface { Area() float64; Nome() string }`
2. Ogni tipo ha i suoi due metodi: `func (r Rettangolo) Nome() string { return "rettangolo" }`.
3. In `PiuGrande` tieni la forma migliore trovata finora mentre scorri la slice.

# Soluzione
```go
package main

import (
	"fmt"
	"math"
)

type Forma interface {
	Area() float64
	Nome() string
}

type Rettangolo struct{ B, H float64 }

func (r Rettangolo) Area() float64 { return r.B * r.H }
func (r Rettangolo) Nome() string  { return "rettangolo" }

type Cerchio struct{ R float64 }

func (c Cerchio) Area() float64 { return math.Pi * c.R * c.R }
func (c Cerchio) Nome() string  { return "cerchio" }

func PiuGrande(forme []Forma) string {
	nome := ""
	max := -1.0
	for _, f := range forme {
		if f.Area() > max {
			max = f.Area()
			nome = f.Nome()
		}
	}
	return nome
}

func main() {
	fmt.Println(PiuGrande([]Forma{Rettangolo{2, 3}, Cerchio{1}}))
}
```
