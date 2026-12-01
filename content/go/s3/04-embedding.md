---
title: Composizione con embedding
type: bug
xp: 30
---

# Spiegazione
Go **non ha ereditarietà**. Al suo posto usa la **composizione**: uno struct può "incorporare" (embed) un altro tipo scrivendone solo il nome, e ne eredita campi e metodi in modo diretto.

```go
type Posizione struct{ X, Y int }
func (p *Posizione) Sposta(dx, dy int) { p.X += dx; p.Y += dy }

type Giocatore struct {
	Posizione          // incorporato: niente nome del campo
	Nome string
}

g := Giocatore{Nome: "Ada"}
g.Sposta(2, 3)          // il metodo di Posizione è "promosso"
fmt.Println(g.X)        // 2
```

Se il tipo esterno definisce un metodo con lo stesso nome, quello vince (ma si può ancora chiamare `g.Posizione.Sposta(...)`).

# Esempio
```go
type Registro struct{ voci []string }
func (r *Registro) Scrivi(s string) { r.voci = append(r.voci, s) }

type Servizio struct {
	*Registro
	Nome string
}
```

# Esercizio
`Cavaliere` incorpora `Personaggio` e deve: avere il metodo `Descrivi()` che aggiunge `" con armatura"` alla descrizione del personaggio, e subire **metà** del danno quando viene colpito (sfruttando il metodo `Colpito` del personaggio). Correggi i bug.

# Codice
```go
package main

import "fmt"

type Personaggio struct {
	Nome string
	Vita int
}

func (p *Personaggio) Colpito(danno int) {
	p.Vita -= danno
}

func (p Personaggio) Descrivi() string {
	return fmt.Sprintf("%s (%d)", p.Nome, p.Vita)
}

type Cavaliere struct {
	p Personaggio
}

func (c *Cavaliere) Colpito(danno int) {
	c.Colpito(danno / 2)
}

func (c Cavaliere) Descrivi() string {
	return c.Descrivi() + " con armatura"
}

func main() {
	c := &Cavaliere{Personaggio{"Lancillotto", 100}}
	c.Colpito(40)
	fmt.Println(c.Descrivi())
}
```

# Test
```go
c := &Cavaliere{Personaggio{"Lancillotto", 100}}
c.Colpito(40)
eq("metà danno", c.Vita, 80)
eq("descrizione", c.Descrivi(), "Lancillotto (80) con armatura")
eq("campo promosso", c.Nome, "Lancillotto")
```

# Suggerimenti
1. Per **incorporare** un tipo si scrive solo il nome del tipo, senza il nome del campo: `Personaggio`.
2. `c.Colpito(...)` dentro `Cavaliere.Colpito` richiama sé stesso all'infinito: per usare il metodo del personaggio scrivi `c.Personaggio.Colpito(...)`. Lo stesso vale per `Descrivi`.

# Soluzione
```go
package main

import "fmt"

type Personaggio struct {
	Nome string
	Vita int
}

func (p *Personaggio) Colpito(danno int) {
	p.Vita -= danno
}

func (p Personaggio) Descrivi() string {
	return fmt.Sprintf("%s (%d)", p.Nome, p.Vita)
}

type Cavaliere struct {
	Personaggio
}

func (c *Cavaliere) Colpito(danno int) {
	c.Personaggio.Colpito(danno / 2)
}

func (c Cavaliere) Descrivi() string {
	return c.Personaggio.Descrivi() + " con armatura"
}

func main() {
	c := &Cavaliere{Personaggio{"Lancillotto", 100}}
	c.Colpito(40)
	fmt.Println(c.Descrivi())
}
```
