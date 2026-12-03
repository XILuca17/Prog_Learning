---
title: "Descrivere un valore: String()"
type: code
xp: 25
---

# Spiegazione
`fmt` conosce l'interfaccia `fmt.Stringer`: se un tipo ha il metodo `String() string`, `Println` e `%v` lo usano per stamparlo.

```go
type Carta struct {
	Valore int
	Seme   string
}
func (c Carta) String() string {
	return fmt.Sprintf("%d di %s", c.Valore, c.Seme)
}
fmt.Println(Carta{7, "cuori"})   // 7 di cuori
```

# Esempio
```go
type Oro int

func (o Oro) String() string { return fmt.Sprintf("%d oro", int(o)) }
```

# Esercizio
Data la struct `Mostro`, aggiungi il metodo `String()` che restituisce ad esempio `Slime (lv 3)`.

# Codice
```go
package main

import "fmt"

type Mostro struct {
	Nome    string
	Livello int
}

// scrivi qui il metodo String

func main() {
	fmt.Println(Mostro{"Slime", 3})
}
```

# Test
```go
m := Mostro{Nome: "Slime", Livello: 3}
eq("String", m.String(), "Slime (lv 3)")
eq("con Sprint", pcfmt.Sprint(Mostro{Nome: "Topo", Livello: 1}), "Topo (lv 1)")
```

# Suggerimenti
1. `func (m Mostro) String() string {`
2. `fmt.Sprintf("%s (lv %d)", m.Nome, m.Livello)`

# Soluzione
```go
package main

import "fmt"

type Mostro struct {
	Nome    string
	Livello int
}

func (m Mostro) String() string {
	return fmt.Sprintf("%s (lv %d)", m.Nome, m.Livello)
}

func main() {
	fmt.Println(Mostro{"Slime", 3})
}
```
