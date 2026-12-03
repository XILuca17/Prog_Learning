---
title: "Incorporare: embedding"
type: code
xp: 25
---

# Spiegazione
Go non ha l'ereditarietà, ma una struct può **incorporarne** un'altra scrivendo solo il tipo. I campi e i metodi incorporati si usano come se fossero propri:

```go
type Personaggio struct {
	Nome string
}
func (p Personaggio) Saluta() string { return "Ciao, sono " + p.Nome }

type Mago struct {
	Personaggio      // incorporato
	Mana int
}
m := Mago{Personaggio{"Merlo"}, 50}
m.Saluta()   // "Ciao, sono Merlo"
m.Nome       // "Merlo"
```

# Esempio
```go
type Base struct{ ID int }
type Utente struct {
	Base
	Nome string
}

u := Utente{Base{7}, "Ada"}
fmt.Println(u.ID)
```

# Esercizio
Data `Personaggio` (con il metodo `Saluta`), crea `Mago` che incorpora `Personaggio` e ha `Mana int`, con il metodo `(m *Mago) Incanta(costo int) bool`: se il mana basta lo toglie e restituisce `true`.

# Codice
```go
package main

import "fmt"

type Personaggio struct {
	Nome string
}

func (p Personaggio) Saluta() string {
	return "Ciao, sono " + p.Nome
}

// scrivi qui la struct Mago e il metodo Incanta

func main() {
	fmt.Println(Personaggio{"Ada"}.Saluta())
}
```

# Test
```go
m := Mago{Personaggio: Personaggio{Nome: "Merlo"}, Mana: 50}
eq("saluta ereditato", m.Saluta(), "Ciao, sono Merlo")
check("incanta", m.Incanta(20))
eq("mana", m.Mana, 30)
check("non basta", !m.Incanta(40))
eq("mana invariato", m.Mana, 30)
```

# Suggerimenti
1. `type Mago struct { Personaggio; Mana int }` (su righe diverse).
2. Il ricevitore di `Incanta` è `*Mago`.

# Soluzione
```go
package main

import "fmt"

type Personaggio struct {
	Nome string
}

func (p Personaggio) Saluta() string {
	return "Ciao, sono " + p.Nome
}

type Mago struct {
	Personaggio
	Mana int
}

func (m *Mago) Incanta(costo int) bool {
	if costo > m.Mana {
		return false
	}
	m.Mana -= costo
	return true
}

func main() {
	fmt.Println(Personaggio{"Ada"}.Saluta())
}
```
