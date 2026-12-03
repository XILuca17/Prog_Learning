---
title: "Boss: l'arena delle struct"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono struct.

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

// scrivi qui la struct Combattente e le sue funzioni

func main() {
	fmt.Println("arena")
}
```

# Fase 1
Crea la struct `Combattente` (`Nome string`, `Vita`, `Forza int`), `NewCombattente(nome string, vita, forza int) *Combattente` e i metodi `Vivo() bool` e `Subisci(d int)` (vita minima 0).

# Test 1
```go
c := NewCombattente("A", 30, 10)
c.Subisci(12)
eq("vita", c.Vita, 18)
c.Subisci(100)
eq("minimo 0", c.Vita, 0)
check("sconfitto", !c.Vivo())
```

# Suggerimenti 1
1. Ricevitori puntatore per `Subisci`.
2. `return &Combattente{nome, vita, forza}`

# Fase 2
Aggiungi `(c *Combattente) Colpisci(altro *Combattente)` che fa subire all'altro la propria forza.

# Test 2
```go
a := NewCombattente("A", 30, 10)
b := NewCombattente("B", 15, 4)
a.Colpisci(b)
eq("colpo", b.Vita, 5)
```

# Suggerimenti 2
1. `altro.Subisci(c.Forza)`
2. Entrambi sono puntatori.

# Fase 3
Scrivi `Duello(a, b *Combattente) string`: colpiscono a turno (prima `a`) finché uno cade; restituisce il nome del vincitore.

# Test 3
```go
eq("duello", Duello(NewCombattente("Ada", 20, 8), NewCombattente("Bob", 30, 5)), "Ada")
eq("duello 2", Duello(NewCombattente("Ada", 5, 1), NewCombattente("Bob", 30, 5)), "Bob")
```

# Suggerimenti 3
1. `for a.Vivo() && b.Vivo() {`
2. Controlla `b.Vivo()` prima che risponda.

# Suggerimenti
1. Ricevitori puntatore per `Subisci`.
2. `return &Combattente{nome, vita, forza}`

# Soluzione
```go
package main

import "fmt"

type Combattente struct {
	Nome  string
	Vita  int
	Forza int
}

func NewCombattente(nome string, vita, forza int) *Combattente {
	return &Combattente{Nome: nome, Vita: vita, Forza: forza}
}

func (c *Combattente) Vivo() bool {
	return c.Vita > 0
}

func (c *Combattente) Subisci(d int) {
	c.Vita -= d
	if c.Vita < 0 {
		c.Vita = 0
	}
}

func (c *Combattente) Colpisci(altro *Combattente) {
	altro.Subisci(c.Forza)
}

func Duello(a, b *Combattente) string {
	for a.Vivo() && b.Vivo() {
		a.Colpisci(b)
		if b.Vivo() {
			b.Colpisci(a)
		}
	}
	if a.Vivo() {
		return a.Nome
	}
	return b.Nome
}

func main() {
	fmt.Println(Duello(NewCombattente("Ada", 20, 8), NewCombattente("Bob", 30, 5)))
}
```
