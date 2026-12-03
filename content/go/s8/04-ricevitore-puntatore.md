---
title: "Metodi che modificano: ricevitore puntatore"
type: code
xp: 25
---

# Spiegazione
Un metodo con ricevitore normale lavora su una **copia**. Per modificare la struct serve un ricevitore **puntatore** `(e *Eroe)`; Go prende l'indirizzo da solo quando chiami `ada.Colpito(10)`.

```go
func (e *Eroe) Cura(n int) {
	e.Vita += n
}
```

# Esempio
```go
type Contatore struct{ N int }

func (c *Contatore) Incrementa() { c.N++ }
```

# Esercizio
Data la struct `Eroe`, scrivi `(e *Eroe) Colpito(danno int)` che toglie vita senza scendere sotto 0, e `(e Eroe) Vivo() bool`.

# Codice
```go
package main

import "fmt"

type Eroe struct {
	Nome string
	Vita int
}

// scrivi qui i metodi

func main() {
	fmt.Println(Eroe{"Ada", 100})
}
```

# Test
```go
ada := Eroe{Nome: "Ada", Vita: 100}
ada.Colpito(30)
eq("colpo", ada.Vita, 70)
check("vivo", ada.Vivo())
ada.Colpito(500)
eq("minimo 0", ada.Vita, 0)
check("sconfitto", !ada.Vivo())
```

# Suggerimenti
1. `func (e *Eroe) Colpito(danno int) {`
2. Con un ricevitore normale la modifica andrebbe persa!

# Soluzione
```go
package main

import "fmt"

type Eroe struct {
	Nome string
	Vita int
}

func (e *Eroe) Colpito(danno int) {
	e.Vita -= danno
	if e.Vita < 0 {
		e.Vita = 0
	}
}

func (e Eroe) Vivo() bool {
	return e.Vita > 0
}

func main() {
	ada := Eroe{"Ada", 100}
	ada.Colpito(30)
	fmt.Println(ada.Vita)
}
```
