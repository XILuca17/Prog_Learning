---
title: "Valori di ritorno con nome"
type: code
xp: 25
---

# Spiegazione
I valori di ritorno possono avere un **nome**: diventano variabili già pronte (con il valore zero) e un `return` da solo le restituisce.

```go
func Statistiche(a, b int) (somma, prodotto int) {
	somma = a + b
	prodotto = a * b
	return
}
```

# Esempio
```go
func Dimezza(n int) (meta int, avanzo bool) {
	meta = n / 2
	avanzo = n%2 == 1
	return
}
```

# Esercizio
Scrivi `Conta(parole []string) (corte, lunghe int)`: quante parole hanno meno di 5 lettere e quante 5 o più (`len(p)`). Usa i ritorni con nome.

# Codice
```go
package main

import "fmt"

// scrivi qui la funzione Conta

func main() {
	fmt.Println("parole")
}
```

# Test
```go
c, l := Conta([]string{"re", "drago", "elfo", "castello"})
eq("corte", c, 2)
eq("lunghe", l, 2)
```

# Suggerimenti
1. `func Conta(parole []string) (corte, lunghe int)`
2. Alla fine un `return` da solo.

# Soluzione
```go
package main

import "fmt"

func Conta(parole []string) (corte, lunghe int) {
	for _, p := range parole {
		if len(p) < 5 {
			corte++
		} else {
			lunghe++
		}
	}
	return
}

func main() {
	fmt.Println(Conta([]string{"re", "drago"}))
}
```
