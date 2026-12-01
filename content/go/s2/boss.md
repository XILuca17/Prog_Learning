---
title: "Boss: il parser di comandi"
type: boss
xp: 120
---

# Spiegazione
Il Terminale Ribelle accetta solo comandi scritti alla perfezione. Per domarlo costruirai un piccolo interprete con **errori, closure, mappe di funzioni, stringhe e defer/recover**.

# Esempio
```go
cmd := map[string]func(int) int{"doppio": func(x int) int { return x * 2 }}
fmt.Println(cmd["doppio"](21))
```

# Esercizio
Una calcolatrice a pila (come quelle delle vecchie calcolatrici scientifiche): i comandi sono parole separate da spazi; i numeri vengono messi sulla pila, gli operatori prendono gli ultimi due numeri.

# Codice
```go
package main

import (
	"errors"
	"fmt"
	"strconv"
	"strings"
)

var ErrPilaVuota = errors.New("pila vuota")

type Calcolatrice struct {
	pila []int
}

func main() {
	fmt.Println("calcolatrice")
}
```

# Fase 1
Scrivi i metodi `(c *Calcolatrice) Metti(n int)` e `(c *Calcolatrice) Togli() (int, error)`, che restituisce `ErrPilaVuota` se la pila è vuota.

# Test 1
```go
c := &Calcolatrice{}
c.Metti(3)
c.Metti(4)
v, err := c.Togli()
eq("togli", v, 4)
check("nessun errore", err == nil, "c'erano numeri: l'errore deve essere nil")
c.Togli()
_, err = c.Togli()
check("pila vuota", errors.Is(err, ErrPilaVuota), "con la pila vuota serve ErrPilaVuota")
```

# Fase 2
Scrivi `Esegui(programma string) (int, error)` (funzione, non metodo): divide il programma in parole; i numeri vanno sulla pila, gli operatori `+`, `-`, `*`, `/` prendono due valori (`a b op` → `a op b`) e rimettono il risultato. Alla fine restituisce l'unico valore rimasto. Una parola sconosciuta dà l'errore `parola sconosciuta: X`.

# Test 2
```go
r, err := Esegui("3 4 +")
eq("somma", r, 7)
r, _ = Esegui("10 2 - 3 *")
eq("espressione", r, 24)
_, err = Esegui("2 ciao +")
check("parola sconosciuta", err != nil && err.Error() == "parola sconosciuta: ciao", "serve l'errore 'parola sconosciuta: ciao'")
_, err = Esegui("+")
check("pila vuota", errors.Is(err, ErrPilaVuota), "un operatore senza numeri deve restituire un errore che contiene ErrPilaVuota")
```

# Fase 3
Rendi l'interprete robusto: la divisione per zero non deve far crashare il programma ma restituire l'errore `divisione per zero` (usa `defer` e `recover`, oppure un controllo esplicito); un programma che lascia più di un valore sulla pila restituisce l'errore `programma incompleto`. Gli spazi in più vanno ignorati.

# Test 3
```go
_, err := Esegui("1 0 /")
check("divisione per zero", err != nil && err.Error() == "divisione per zero", "serve l'errore 'divisione per zero'")
_, err = Esegui("1 2")
check("incompleto", err != nil && err.Error() == "programma incompleto", "serve l'errore 'programma incompleto'")
r, err := Esegui("   8   2  /  ")
eq("spazi", r, 4)
check("ok", err == nil, "con spazi in più deve funzionare")
```

# Suggerimenti
1. `Metti` usa `append`; `Togli` legge l'ultimo elemento e accorcia la slice con `c.pila = c.pila[:len(c.pila)-1]`.
2. In `Esegui` crea una mappa `ops := map[string]func(a, b int) int{...}` e scorri `strings.Fields(programma)`: se la parola è un operatore togli due valori (prima `b`, poi `a`), se `strconv.Atoi` funziona metti il numero, altrimenti restituisci `fmt.Errorf("parola sconosciuta: %s", parola)`.
3. Per la divisione controlla `b == 0` prima di dividere; alla fine verifica che sulla pila resti esattamente un valore.

# Soluzione
```go
package main

import (
	"errors"
	"fmt"
	"strconv"
	"strings"
)

var ErrPilaVuota = errors.New("pila vuota")

type Calcolatrice struct {
	pila []int
}

func (c *Calcolatrice) Metti(n int) {
	c.pila = append(c.pila, n)
}

func (c *Calcolatrice) Togli() (int, error) {
	if len(c.pila) == 0 {
		return 0, ErrPilaVuota
	}
	v := c.pila[len(c.pila)-1]
	c.pila = c.pila[:len(c.pila)-1]
	return v, nil
}

func Esegui(programma string) (int, error) {
	c := &Calcolatrice{}
	ops := map[string]func(a, b int) (int, error){
		"+": func(a, b int) (int, error) { return a + b, nil },
		"-": func(a, b int) (int, error) { return a - b, nil },
		"*": func(a, b int) (int, error) { return a * b, nil },
		"/": func(a, b int) (int, error) {
			if b == 0 {
				return 0, errors.New("divisione per zero")
			}
			return a / b, nil
		},
	}
	for _, parola := range strings.Fields(programma) {
		if op, ok := ops[parola]; ok {
			b, err := c.Togli()
			if err != nil {
				return 0, fmt.Errorf("operatore %s: %w", parola, err)
			}
			a, err := c.Togli()
			if err != nil {
				return 0, fmt.Errorf("operatore %s: %w", parola, err)
			}
			r, err := op(a, b)
			if err != nil {
				return 0, err
			}
			c.Metti(r)
			continue
		}
		n, err := strconv.Atoi(parola)
		if err != nil {
			return 0, fmt.Errorf("parola sconosciuta: %s", parola)
		}
		c.Metti(n)
	}
	if len(c.pila) != 1 {
		return 0, errors.New("programma incompleto")
	}
	return c.pila[0], nil
}

func main() {
	fmt.Println("calcolatrice")
}
```
