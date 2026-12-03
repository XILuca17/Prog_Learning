---
title: "Avvolgere e riconoscere errori"
type: code
xp: 25
---

# Spiegazione
- Un errore **sentinella** è una variabile da confrontare: `var ErrVuoto = errors.New("lista vuota")`
- `fmt.Errorf("contesto: %w", err)` **avvolge** un errore aggiungendo informazioni
- `errors.Is(err, ErrVuoto)` controlla se nella catena c'è quell'errore

```go
if err != nil {
	return fmt.Errorf("lettura del file: %w", err)
}
```

# Esempio
```go
var ErrChiusa = errors.New("porta chiusa")
err := fmt.Errorf("entrata: %w", ErrChiusa)
fmt.Println(err, errors.Is(err, ErrChiusa))
```

# Esercizio
Dichiara `ErrVuoto` (`"lista vuota"`), scrivi `Media(n []float64) (float64, error)` che lo restituisce con la lista vuota, e `MediaVoti(classe string, n []float64) (float64, error)` che chiama `Media` e, in caso di errore, lo **avvolge** come `"classe 3A: lista vuota"`.

# Codice
```go
package main

import (
	"errors"
	"fmt"
)

// scrivi qui ErrVuoto, Media e MediaVoti

func main() {
	fmt.Println(errors.New("da fare"))
}
```

# Test
```go
m, err := MediaVoti("1B", []float64{6, 8})
eq("media", m, 7.0)
check("ok", err == nil)
_, err = MediaVoti("3A", nil)
check("messaggio", err != nil && err.Error() == "classe 3A: lista vuota", "atteso: classe 3A: lista vuota")
check("avvolto", errors.Is(err, ErrVuoto), "usa %w per avvolgere ErrVuoto")
```

# Suggerimenti
1. `var ErrVuoto = errors.New("lista vuota")`
2. `fmt.Errorf("classe %s: %w", classe, err)`

# Soluzione
```go
package main

import (
	"errors"
	"fmt"
)

var ErrVuoto = errors.New("lista vuota")

func Media(n []float64) (float64, error) {
	if len(n) == 0 {
		return 0, ErrVuoto
	}
	t := 0.0
	for _, x := range n {
		t += x
	}
	return t / float64(len(n)), nil
}

func MediaVoti(classe string, n []float64) (float64, error) {
	m, err := Media(n)
	if err != nil {
		return 0, fmt.Errorf("classe %s: %w", classe, err)
	}
	return m, nil
}

func main() {
	fmt.Println(MediaVoti("3A", nil))
}
```
