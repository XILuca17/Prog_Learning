---
title: Struct e metodi
type: order
xp: 30
---

# Spiegazione
Uno **struct** raggruppa dati:

```go
type Eroe struct {
	Nome string
	Vite int
}
e := Eroe{Nome: "Ada", Vite: 3}
fmt.Println(e.Nome)
```

Un **metodo** è una funzione legata a un tipo. Se deve modificare lo struct, il "ricevitore" deve essere un **puntatore** (`*Eroe`):

```go
func (e *Eroe) Colpito() {
	e.Vite--
}
```

# Esempio
```go
type Rettangolo struct{ L, H float64 }

func (r Rettangolo) Area() float64 {
	return r.L * r.H
}
```

# Esercizio
Riordina le righe per definire il tipo `Contatore` con il metodo `Incrementa()` (che aumenta `Valore` di 1) e il metodo `Azzera()`.

# Codice
```go
package main

type Contatore struct {
	Valore int
}

func (c *Contatore) Incrementa() {
	c.Valore++
}

func (c *Contatore) Azzera() {
	c.Valore = 0
}
```

# Test
```go
c := &Contatore{}
c.Incrementa()
c.Incrementa()
c.Incrementa()
eq("dopo 3 incrementi", c.Valore, 3)
c.Azzera()
eq("azzerato", c.Valore, 0)
```

# Suggerimenti
1. Il file inizia con `package main`, poi viene la definizione del tipo.
2. Lo struct ha una sola riga di campi (`Valore int`) chiusa da `}`.
3. Ogni metodo: firma con `func (c *Contatore)`, una riga di corpo, `}`.

# Soluzione
```go
package main

type Contatore struct {
	Valore int
}

func (c *Contatore) Incrementa() {
	c.Valore++
}

func (c *Contatore) Azzera() {
	c.Valore = 0
}
```
