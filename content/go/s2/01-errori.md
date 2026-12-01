---
title: Più valori di ritorno ed errori
type: code
xp: 25
---

# Spiegazione
In Go una funzione può restituire **più valori**. Per convenzione l'ultimo è un `error`, che vale `nil` se tutto è andato bene:

```go
func Dividi(a, b float64) (float64, error) {
	if b == 0 {
		return 0, errors.New("divisione per zero")
	}
	return a / b, nil
}

r, err := Dividi(1, 0)
if err != nil {
	fmt.Println("Errore:", err)
}
```

- `fmt.Errorf("contesto: %w", err)` **avvolge** un errore aggiungendo informazioni
- `errors.Is(err, ErrNonTrovato)` controlla se in una catena c'è un certo errore
- gli errori "sentinella" si dichiarano come variabili: `var ErrNonTrovato = errors.New("non trovato")`

# Esempio
```go
n, err := strconv.Atoi("42x")
if err != nil {
	fmt.Println("non è un numero")
}
```

# Esercizio
Scrivi:

1. la variabile `ErrVuoto` con il messaggio `"lista vuota"`
2. `Media(numeri []float64) (float64, error)` che restituisce `ErrVuoto` se la lista è vuota
3. `LeggiEta(s string) (int, error)` che converte il testo con `strconv.Atoi`; se la conversione fallisce restituisce un errore che **avvolge** quello originale con il prefisso `"età non valida: "`, e se il numero è negativo restituisce l'errore `"età negativa"`

# Codice
```go
package main

import (
	"errors"
	"fmt"
	"strconv"
)

// scrivi qui

func main() {
	fmt.Println(Media([]float64{2, 4}))
}
```

# Test
```go
m, err := Media([]float64{1, 2, 3, 6})
eq("media", m, 3.0)
check("nessun errore", err == nil, "con numeri validi l'errore deve essere nil")
_, err = Media(nil)
check("lista vuota", errors.Is(err, ErrVuoto), "con la lista vuota serve ErrVuoto")
e, err := LeggiEta("36")
eq("età", e, 36)
_, err = LeggiEta("tanti")
check("errore avvolto", err != nil && pcstrings.HasPrefix(err.Error(), "età non valida: ") && errors.Unwrap(err) != nil, "l'errore deve avvolgere quello di Atoi con %w")
_, err = LeggiEta("-3")
check("età negativa", err != nil && err.Error() == "età negativa", "serve l'errore 'età negativa'")
```

# Suggerimenti
1. `var ErrVuoto = errors.New("lista vuota")`
2. In `Media` somma con un ciclo `for _, n := range numeri` e dividi per `float64(len(numeri))`.
3. In `LeggiEta`: `return 0, fmt.Errorf("età non valida: %w", err)`.

# Soluzione
```go
package main

import (
	"errors"
	"fmt"
	"strconv"
)

var ErrVuoto = errors.New("lista vuota")

func Media(numeri []float64) (float64, error) {
	if len(numeri) == 0 {
		return 0, ErrVuoto
	}
	tot := 0.0
	for _, n := range numeri {
		tot += n
	}
	return tot / float64(len(numeri)), nil
}

func LeggiEta(s string) (int, error) {
	n, err := strconv.Atoi(s)
	if err != nil {
		return 0, fmt.Errorf("età non valida: %w", err)
	}
	if n < 0 {
		return 0, errors.New("età negativa")
	}
	return n, nil
}

func main() {
	fmt.Println(Media([]float64{2, 4}))
}
```
