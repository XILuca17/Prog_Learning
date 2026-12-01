---
title: "Boss: lo zoo virtuale"
type: boss
xp: 140
---

# Spiegazione
Il Guardiano dello Zoo Virtuale vuole un sistema per i suoi animali fatto alla maniera di Go: **interfacce, composizione, ricevitori puntatore, type switch e Stringer**.

# Esempio
```go
type Verso interface{ Verso() string }
```

# Esercizio
Ogni animale incorpora `Base` (nome ed energia) e implementa l'interfaccia `Animale`.

# Codice
```go
package main

import (
	"fmt"
	"sort"
)

type Animale interface {
	Verso() string
	Mangia(kg int)
	Energia() int
}

type Base struct {
	Nome    string
	energia int
}

func main() {
	fmt.Println("zoo")
}
```

# Fase 1
Dai a `Base` i metodi `Energia() int` e `Mangia(kg int)` (l'energia aumenta di `kg * 10`, massimo 100). Crea `Leone` e `Pappagallo` che incorporano `*Base` e hanno `Verso()`: `"ROAR"` e `"Ciao! Ciao!"`. Il costruttore `NuovaBase(nome string) *Base` crea un animale con energia 50.

# Test 1
```go
l := &Leone{NuovaBase("Simba")}
p := &Pappagallo{NuovaBase("Coco")}
var animali []Animale = []Animale{l, p}
eq("versi", []string{animali[0].Verso(), animali[1].Verso()}, []string{"ROAR", "Ciao! Ciao!"})
l.Mangia(3)
eq("energia", l.Energia(), 80)
l.Mangia(10)
eq("massimo 100", l.Energia(), 100)
eq("nome promosso", p.Nome, "Coco")
```

# Fase 2
Il pappagallo mangia poco: **ridefinisci** `Mangia` per `Pappagallo` in modo che guadagni il **doppio** dell'energia (sempre massimo 100), riusando il metodo di `Base`. Aggiungi a `Leone` e `Pappagallo` il metodo `String()` che restituisce ad esempio `"Simba il leone (80)"` e `"Coco il pappagallo (60)"`.

# Test 2
```go
p := &Pappagallo{NuovaBase("Coco")}
p.Mangia(1)
eq("doppia energia", p.Energia(), 70)
l := &Leone{NuovaBase("Simba")}
eq("stringer leone", pcfmt.Sprint(l), "Simba il leone (50)")
eq("stringer pappagallo", pcfmt.Sprint(p), "Coco il pappagallo (70)")
```

# Fase 3
Scrivi `Rapporto(animali []Animale) []string`: per ogni animale una riga con il suo `String()`, seguita da `" ruggisce"` per i leoni e `" parla"` per i pappagalli (usa un type switch); le righe sono ordinate per energia **decrescente**.

# Test 3
```go
l := &Leone{NuovaBase("Simba")}
p := &Pappagallo{NuovaBase("Coco")}
p.Mangia(2)
eq("rapporto", Rapporto([]Animale{l, p}), []string{"Coco il pappagallo (90) parla", "Simba il leone (50) ruggisce"})
```

# Suggerimenti
1. `func NuovaBase(nome string) *Base { return &Base{Nome: nome, energia: 50} }`, `type Leone struct{ *Base }` e `func (b *Base) Mangia(kg int) { b.energia = min(100, b.energia+kg*10) }` (oppure con un `if`).
2. `func (p *Pappagallo) Mangia(kg int) { p.Base.Mangia(kg * 2) }` e `func (l *Leone) String() string { return fmt.Sprintf("%s il leone (%d)", l.Nome, l.Energia()) }`.
3. Copia la slice, ordinala con `sort.Slice` per `Energia()` e costruisci le righe con `switch a := x.(type) { case *Leone: ... case *Pappagallo: ... }`.

# Soluzione
```go
package main

import (
	"fmt"
	"sort"
)

type Animale interface {
	Verso() string
	Mangia(kg int)
	Energia() int
}

type Base struct {
	Nome    string
	energia int
}

func NuovaBase(nome string) *Base {
	return &Base{Nome: nome, energia: 50}
}

func (b *Base) Energia() int { return b.energia }

func (b *Base) Mangia(kg int) {
	b.energia += kg * 10
	if b.energia > 100 {
		b.energia = 100
	}
}

type Leone struct{ *Base }

func (l *Leone) Verso() string  { return "ROAR" }
func (l *Leone) String() string { return fmt.Sprintf("%s il leone (%d)", l.Nome, l.Energia()) }

type Pappagallo struct{ *Base }

func (p *Pappagallo) Verso() string  { return "Ciao! Ciao!" }
func (p *Pappagallo) Mangia(kg int)  { p.Base.Mangia(kg * 2) }
func (p *Pappagallo) String() string { return fmt.Sprintf("%s il pappagallo (%d)", p.Nome, p.Energia()) }

func Rapporto(animali []Animale) []string {
	ordinati := append([]Animale{}, animali...)
	sort.Slice(ordinati, func(i, j int) bool { return ordinati[i].Energia() > ordinati[j].Energia() })
	righe := []string{}
	for _, x := range ordinati {
		switch a := x.(type) {
		case *Leone:
			righe = append(righe, a.String()+" ruggisce")
		case *Pappagallo:
			righe = append(righe, a.String()+" parla")
		}
	}
	return righe
}

func main() {
	fmt.Println("zoo")
}
```
