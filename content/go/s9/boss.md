---
title: "Boss: il Re dei Gopher"
type: boss
xp: 120
---

# Spiegazione
Il re mette alla prova interfacce ed errori.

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

import (
	"errors"
	"fmt"
)

// scrivi qui l'interfaccia, i tipi e le funzioni

func main() {
	fmt.Println(errors.New("il re attende"))
}
```

# Fase 1
Crea l'interfaccia `Incantesimo` con `Costo() int` e `Nome() string`, e i tipi `Fuoco` (costo 5) e `Gelo` (costo 3) che la soddisfano (struct vuote).

# Test 1
```go
var i Incantesimo = Fuoco{}
eq("fuoco", i.Costo(), 5)
i = Gelo{}
eq("gelo nome", i.Nome(), "gelo")
```

# Suggerimenti 1
1. `type Fuoco struct{}` con `func (Fuoco) Costo() int { return 5 }`
2. Nomi: `"fuoco"` e `"gelo"`.

# Fase 2
Dichiara `ErrMana` (`"mana insufficiente"`) e scrivi `Lancia(mana int, inc Incantesimo) (int, error)`: il mana rimasto, oppure un errore che avvolge `ErrMana` come `"fuoco: mana insufficiente"`.

# Test 2
```go
m, err := Lancia(10, Fuoco{})
eq("rimasto", m, 5)
check("ok", err == nil)
_, err = Lancia(2, Gelo{})
check("errore", errors.Is(err, ErrMana), "avvolgi ErrMana con %w")
check("messaggio", err != nil && err.Error() == "gelo: mana insufficiente")
```

# Suggerimenti 2
1. `fmt.Errorf("%s: %w", inc.Nome(), ErrMana)`
2. Altrimenti `return mana - inc.Costo(), nil`.

# Fase 3
Scrivi `Sequenza(mana int, incs []Incantesimo) (lanciati int, err error)`: lancia in ordine finché il mana basta; al primo errore si ferma e lo restituisce.

# Test 3
```go
n, err := Sequenza(12, []Incantesimo{Fuoco{}, Gelo{}, Fuoco{}})
eq("lanciati", n, 2)
check("errore mana", errors.Is(err, ErrMana))
n, err = Sequenza(20, []Incantesimo{Gelo{}})
eq("tutti", n, 1)
check("nessun errore", err == nil)
```

# Suggerimenti 3
1. `mana, err = Lancia(mana, inc)` nel ciclo.
2. Se `err != nil` fai `return`.

# Suggerimenti
1. `type Fuoco struct{}` con `func (Fuoco) Costo() int { return 5 }`
2. Nomi: `"fuoco"` e `"gelo"`.

# Soluzione
```go
package main

import (
	"errors"
	"fmt"
)

type Incantesimo interface {
	Costo() int
	Nome() string
}

type Fuoco struct{}

func (Fuoco) Costo() int    { return 5 }
func (Fuoco) Nome() string { return "fuoco" }

type Gelo struct{}

func (Gelo) Costo() int    { return 3 }
func (Gelo) Nome() string { return "gelo" }

var ErrMana = errors.New("mana insufficiente")

func Lancia(mana int, inc Incantesimo) (int, error) {
	if inc.Costo() > mana {
		return mana, fmt.Errorf("%s: %w", inc.Nome(), ErrMana)
	}
	return mana - inc.Costo(), nil
}

func Sequenza(mana int, incs []Incantesimo) (lanciati int, err error) {
	for _, inc := range incs {
		mana, err = Lancia(mana, inc)
		if err != nil {
			return
		}
		lanciati++
	}
	return
}

func main() {
	fmt.Println(Lancia(10, Fuoco{}))
}
```
