---
title: "Gli errori sono valori"
type: code
xp: 25
---

# Spiegazione
In Go gli errori non si "lanciano": una funzione che può fallire restituisce un valore di tipo `error` come **ultimo** risultato, `nil` se è andato tutto bene.

```go
func Dividi(a, b int) (int, error) {
	if b == 0 {
		return 0, errors.New("divisione per zero")
	}
	return a / b, nil
}

if r, err := Dividi(1, 0); err != nil {
	fmt.Println("Errore:", err)
}
```

# Esempio
```go
n, err := strconv.Atoi("12x")
if err != nil {
	fmt.Println("non è un numero")
}
fmt.Println(n)
```

# Esercizio
Scrivi `Preleva(saldo, importo int) (int, error)`: il nuovo saldo, oppure l'errore `"saldo insufficiente"` se l'importo supera il saldo, oppure `"importo non valido"` se è minore o uguale a 0.

# Codice
```go
package main

import (
	"errors"
	"fmt"
)

func Preleva(saldo, importo int) (int, error) {
	// scrivi qui
	return 0, nil
}

func main() {
	fmt.Println(Preleva(100, 30))
}
```

# Test
```go
s, err := Preleva(100, 30)
eq("prelievo", s, 70)
check("nessun errore", err == nil)
_, err = Preleva(10, 50)
check("insufficiente", err != nil && err.Error() == "saldo insufficiente", "serve l'errore saldo insufficiente")
_, err = Preleva(10, 0)
check("non valido", err != nil && err.Error() == "importo non valido", "serve l'errore importo non valido")
```

# Suggerimenti
1. `errors.New("saldo insufficiente")`
2. Se va tutto bene: `return saldo - importo, nil`.

# Soluzione
```go
package main

import (
	"errors"
	"fmt"
)

func Preleva(saldo, importo int) (int, error) {
	if importo <= 0 {
		return saldo, errors.New("importo non valido")
	}
	if importo > saldo {
		return saldo, errors.New("saldo insufficiente")
	}
	return saldo - importo, nil
}

func main() {
	fmt.Println(Preleva(100, 30))
}
```
