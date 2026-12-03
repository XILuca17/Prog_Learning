---
title: "Aspettare più canali: select"
type: code
xp: 25
---

# Spiegazione
`select` aspetta **il primo** tra più canali pronti. Con `time.After` si crea un **timeout**:

```go
select {
case v := <-risultati:
	fmt.Println("arrivato", v)
case <-time.After(100 * time.Millisecond):
	fmt.Println("troppo lento!")
}
```

# Esempio
```go
veloce := make(chan string, 1)
veloce <- "eccomi"
select {
case m := <-veloce:
	fmt.Println(m)
case <-time.After(time.Second):
	fmt.Println("timeout")
}
```

# Esercizio
Scrivi `ConTimeout(lavoro func() int, ms int) (int, bool)`: esegue `lavoro` in una goroutine; se finisce entro `ms` millisecondi restituisce il risultato e `true`, altrimenti 0 e `false`.

# Codice
```go
package main

import (
	"fmt"
	"time"
)

func ConTimeout(lavoro func() int, ms int) (int, bool) {
	// scrivi qui
	return 0, false
}

func main() {
	fmt.Println(ConTimeout(func() int { return 7 }, 100))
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
1. Un canale bufferizzato (`make(chan int, 1)`) evita che la goroutine resti bloccata.
2. `time.Duration(ms) * time.Millisecond`

# Soluzione
```go
package main

import (
	"fmt"
	"time"
)

func ConTimeout(lavoro func() int, ms int) (int, bool) {
	ch := make(chan int, 1)
	go func() { ch <- lavoro() }()
	select {
	case v := <-ch:
		return v, true
	case <-time.After(time.Duration(ms) * time.Millisecond):
		return 0, false
	}
}

func main() {
	fmt.Println(ConTimeout(func() int { return 7 }, 100))
}
```
