---
title: "Costruttori: funzioni New"
type: code
xp: 25
---

# Spiegazione
Go non ha costruttori speciali: per convenzione si scrive una funzione `NewTipo` che prepara la struct e restituisce un **puntatore** (`&Tipo{...}`):

```go
func NewEroe(nome string) *Eroe {
	return &Eroe{Nome: nome, Vita: 100}
}
e := NewEroe("Ada")
e.Vita -= 5     // i campi si usano normalmente anche dal puntatore
```

# Esempio
```go
type Moneta struct{ Valore int }

func NewMoneta() *Moneta { return &Moneta{Valore: 1} }
```

# Esercizio
Data la struct `Conto`, scrivi `NewConto(titolare string) *Conto` (saldo 0) e il metodo `(c *Conto) Versa(importo int) int` che aggiunge e restituisce il saldo.

# Codice
```go
package main

import "fmt"

type Conto struct {
	Titolare string
	Saldo    int
}

// scrivi qui NewConto e Versa

func main() {
	fmt.Println(Conto{})
}
```

# Test
```go
c := NewConto("Ada")
eq("titolare", c.Titolare, "Ada")
eq("saldo iniziale", c.Saldo, 0)
eq("versa", c.Versa(50), 50)
eq("versa ancora", c.Versa(20), 70)
```

# Suggerimenti
1. `return &Conto{Titolare: titolare}`
2. Il ricevitore di `Versa` è un puntatore.

# Soluzione
```go
package main

import "fmt"

type Conto struct {
	Titolare string
	Saldo    int
}

func NewConto(titolare string) *Conto {
	return &Conto{Titolare: titolare}
}

func (c *Conto) Versa(importo int) int {
	c.Saldo += importo
	return c.Saldo
}

func main() {
	c := NewConto("Ada")
	fmt.Println(c.Versa(50))
}
```
