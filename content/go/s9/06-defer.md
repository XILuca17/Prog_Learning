---
title: "Alla fine: defer, panic e recover"
type: code
xp: 25
---

# Spiegazione
`defer` rimanda una chiamata a quando la funzione **termina** (in ordine inverso se sono più di una). Si usa per "fare pulizia". Insieme a `recover`, può anche fermare un `panic` (un errore grave che altrimenti chiude il programma):

```go
func Sicura() (msg string) {
	defer func() {
		if r := recover(); r != nil {
			msg = fmt.Sprint("recuperato: ", r)
		}
	}()
	panic("boom")
}
```

# Esempio
```go
defer fmt.Println("terzo")
defer fmt.Println("secondo")
fmt.Println("primo")
```

# Esercizio
Scrivi `Prova(f func() int) (risultato int, ok bool)`: esegue `f`; se va tutto bene restituisce il risultato e `true`, se `f` va in **panic** restituisce 0 e `false` (usa `defer` e `recover`).

# Codice
```go
package main

import "fmt"

func Prova(f func() int) (risultato int, ok bool) {
	// scrivi qui
	return 0, false
}

func main() {
	fmt.Println(Prova(func() int { return 7 }))
}
```

# Test
```go
r, ok := Prova(func() int { return 7 })
eq("valido", r, 7)
check("ok", ok)
r, ok = Prova(func() int { panic("boom") })
eq("panic", r, 0)
check("non ok", !ok, "in caso di panic ok deve essere false")
zero := 0
_, ok = Prova(func() int { return 10 / zero })
check("divisione per zero", !ok)
```

# Suggerimenti
1. I ritorni con nome si possono cambiare dentro il `defer`.
2. `defer func() { if recover() != nil { ... } }()`

# Soluzione
```go
package main

import "fmt"

func Prova(f func() int) (risultato int, ok bool) {
	defer func() {
		if recover() != nil {
			risultato, ok = 0, false
		}
	}()
	return f(), true
}

func main() {
	fmt.Println(Prova(func() int { return 7 }))
}
```
