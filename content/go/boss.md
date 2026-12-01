---
title: "Boss: la coda del server"
type: boss
xp: 100
---

# Spiegazione
Un server riceve **richieste** e le deve smistare. Userai struct, slice, map, metodi ed errori.

In Go gli errori sono valori: una funzione restituisce spesso `(risultato, error)`. Se tutto va bene l'errore è `nil`:

```go
import "errors"

func Dividi(a, b int) (int, error) {
	if b == 0 {
		return 0, errors.New("divisione per zero")
	}
	return a / b, nil
}
```

# Esempio
```go
r, err := Dividi(10, 0)
if err != nil {
	fmt.Println("Errore:", err)
}
```

# Esercizio
Scrivi il tipo `Coda` (usa uno struct con uno slice di `Richiesta`) con:

1. `func (c *Coda) Aggiungi(r Richiesta)` → mette la richiesta in fondo
2. `func (c *Coda) Prossima() (Richiesta, error)` → toglie e restituisce la **prima** richiesta; se la coda è vuota restituisce un errore
3. `func (c *Coda) PerPriorita() map[int]int` → quante richieste ci sono per ogni priorità

Lo struct `Richiesta` è già pronto.

# Codice
```go
package main

import "errors"

type Richiesta struct {
	Percorso string
	Priorita int
}

// scrivi qui il tipo Coda e i suoi metodi
```

# Fase 1
Scrivi il tipo `Coda` con `Aggiungi` e `PerPriorita`.

# Test 1
```go
c1 := &Coda{}
c1.Aggiungi(Richiesta{"/home", 1})
c1.Aggiungi(Richiesta{"/login", 2})
c1.Aggiungi(Richiesta{"/shop", 1})
eq("per priorità", c1.PerPriorita(), map[int]int{1: 2, 2: 1})
```

# Fase 2
Scrivi `Prossima()`: restituisce la prima richiesta, oppure un errore se la coda è vuota.

# Test 2
```go
c2 := &Coda{}
_, err := c2.Prossima()
check("coda vuota: errore", err != nil, "con la coda vuota Prossima deve restituire un errore")
c2.Aggiungi(Richiesta{"/home", 1})
r, err := c2.Prossima()
check("nessun errore", err == nil, "c'era una richiesta: l'errore deve essere nil")
eq("la richiesta giusta", r.Percorso, "/home")
```

# Fase 3
Fai funzionare tutto insieme: l'ordine di arrivo va rispettato e `PerPriorita` deve tenere conto delle richieste già tolte.

# Test 3
```go
c3 := &Coda{}
c3.Aggiungi(Richiesta{"/a", 1})
c3.Aggiungi(Richiesta{"/b", 2})
c3.Aggiungi(Richiesta{"/c", 1})
r1, _ := c3.Prossima()
r2, _ := c3.Prossima()
eq("prima arrivata", r1.Percorso, "/a")
eq("seconda arrivata", r2.Percorso, "/b")
eq("ne resta una", c3.PerPriorita(), map[int]int{1: 1})
```

# Suggerimenti
1. `type Coda struct { richieste []Richiesta }`.
2. Per togliere il primo elemento: `primo := c.richieste[0]` e poi `c.richieste = c.richieste[1:]`.
3. In `PerPriorita` crea la mappa con `conta := map[int]int{}` e fai `conta[r.Priorita]++` per ogni richiesta.

# Soluzione
```go
package main

import "errors"

type Richiesta struct {
	Percorso string
	Priorita int
}

type Coda struct {
	richieste []Richiesta
}

func (c *Coda) Aggiungi(r Richiesta) {
	c.richieste = append(c.richieste, r)
}

func (c *Coda) Prossima() (Richiesta, error) {
	if len(c.richieste) == 0 {
		return Richiesta{}, errors.New("coda vuota")
	}
	primo := c.richieste[0]
	c.richieste = c.richieste[1:]
	return primo, nil
}

func (c *Coda) PerPriorita() map[int]int {
	conta := map[int]int{}
	for _, r := range c.richieste {
		conta[r.Priorita]++
	}
	return conta
}
```
