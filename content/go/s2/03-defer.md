---
title: defer, panic e recover
type: bug
xp: 30
---

# Spiegazione
`defer` rimanda l'esecuzione di una chiamata alla **fine** della funzione, qualunque cosa succeda. È perfetto per "pulire" (chiudere file, sbloccare mutex):

```go
f, err := os.Open("dati.txt")
if err != nil { return err }
defer f.Close()     // eseguito all'uscita della funzione
```

Più `defer` vengono eseguiti in ordine **inverso** (l'ultimo registrato per primo).

`panic` ferma il programma in caso di errore irrecuperabile. Dentro una funzione rimandata con `defer`, `recover()` può **catturare** il panic e far continuare il programma:

```go
func sicura() (msg string) {
	defer func() {
		if r := recover(); r != nil {
			msg = fmt.Sprint("recuperato: ", r)
		}
	}()
	panic("boom")
}
```

In Go gli errori normali si gestiscono con i valori `error`; `panic` è solo per i casi davvero eccezionali.

# Esempio
```go
for i := 1; i <= 3; i++ {
	defer fmt.Print(i, " ")   // stampa 3 2 1 alla fine
}
```

# Esercizio
`ProvaDividi(a, b)` deve restituire il risultato di `a / b`, oppure, se la divisione va in panic (divisione per zero tra interi), l'errore `"divisione impossibile"`. `Registro` deve restituire le azioni nell'ordine in cui i `defer` vengono eseguiti. Correggi i bug.

# Codice
```go
package main

import (
	"errors"
	"fmt"
)

func ProvaDividi(a, b int) (risultato int, err error) {
	if r := recover(); r != nil {
		err = errors.New("divisione impossibile")
	}
	risultato = a / b
	return
}

func Registro() (log []string) {
	defer func() { log = append(log, "primo defer") }()
	defer func() { log = append(log, "secondo defer") }()
	log = append(log, "corpo")
	return
}

func main() {
	fmt.Println(ProvaDividi(10, 2))
}
```

# Test
```go
r, err := ProvaDividi(10, 2)
eq("divisione", r, 5)
check("nessun errore", err == nil, "10/2 non deve dare errore")
_, err = ProvaDividi(1, 0)
check("errore", err != nil && err.Error() == "divisione impossibile", "1/0 deve restituire l'errore 'divisione impossibile'")
eq("ordine dei defer", Registro(), []string{"corpo", "secondo defer", "primo defer"})
```

# Suggerimenti
1. `recover()` funziona solo **dentro una funzione chiamata con `defer`**: va spostato in un `defer func() { ... }()` all'inizio di `ProvaDividi`.
2. L'ordine dei `defer` è già quello giusto: guarda il test e controlla di non averlo cambiato.

# Soluzione
```go
package main

import (
	"errors"
	"fmt"
)

func ProvaDividi(a, b int) (risultato int, err error) {
	defer func() {
		if r := recover(); r != nil {
			err = errors.New("divisione impossibile")
		}
	}()
	risultato = a / b
	return
}

func Registro() (log []string) {
	defer func() { log = append(log, "primo defer") }()
	defer func() { log = append(log, "secondo defer") }()
	log = append(log, "corpo")
	return
}

func main() {
	fmt.Println(ProvaDividi(10, 2))
}
```
