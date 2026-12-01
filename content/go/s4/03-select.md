---
title: select e timeout
type: fill
xp: 35
---

# Spiegazione
`select` aspetta su **più canali** contemporaneamente ed esegue il primo caso pronto:

```go
select {
case msg := <-messaggi:
	fmt.Println("arrivato", msg)
case <-time.After(1 * time.Second):
	fmt.Println("tempo scaduto")
default:
	fmt.Println("nessuno pronto, non aspetto")   // facoltativo
}
```

È lo strumento per i **timeout**, per fermare goroutine (con un canale "fine" o un `context.Context`) e per combinare più sorgenti di dati.

# Esempio
```go
fine := make(chan struct{})
go func() {
	for {
		select {
		case <-fine:
			return
		default:
			// lavoro...
		}
	}
}()
close(fine)   // ferma la goroutine
```

# Esercizio
Completa `ConTimeout(lavoro func() int, ms int) (int, bool)`: esegue il lavoro in una goroutine e restituisce il risultato con `true`, oppure `0, false` se il lavoro non finisce entro `ms` millisecondi.

# Codice
```go
package main

import (
	"fmt"
	"time"
)

func ConTimeout(lavoro func() int, ms int) (int, bool) {
	risultato := make(chan int, 1)
	___ func() {
		risultato <- lavoro()
	}()
	___ {
	case v := <-___:
		return v, true
	case <-time.___(time.Duration(ms) * time.Millisecond):
		return 0, false
	}
}

func main() {
	fmt.Println(ConTimeout(func() int { return 42 }, 100))
}
```

# Test
```go
v, ok := ConTimeout(func() int { return 7 }, 200)
eq("in tempo", v, 7)
check("ok", ok, "il lavoro veloce deve riuscire")
_, ok = ConTimeout(func() int { time.Sleep(300 * time.Millisecond); return 1 }, 20)
check("scaduto", !ok, "il lavoro lento deve andare in timeout")
```

# Suggerimenti
1. Per avviare una goroutine si usa `go`.
2. Per aspettare su più canali si usa `select`, ricevendo da `risultato`.
3. Il canale che "suona" dopo un certo tempo si crea con `time.After`.

# Soluzione
```go
package main

import (
	"fmt"
	"time"
)

func ConTimeout(lavoro func() int, ms int) (int, bool) {
	risultato := make(chan int, 1)
	go func() {
		risultato <- lavoro()
	}()
	select {
	case v := <-risultato:
		return v, true
	case <-time.After(time.Duration(ms) * time.Millisecond):
		return 0, false
	}
}

func main() {
	fmt.Println(ConTimeout(func() int { return 42 }, 100))
}
```
