---
title: "Da testo a numero: strconv"
type: code
xp: 25
---

# Spiegazione
Il pacchetto `strconv` converte tra testo e numeri:

```go
n, err := strconv.Atoi("42")    // 42, nil
_, err = strconv.Atoi("ciao")   // err != nil
s := strconv.Itoa(7)            // "7"
```

`Atoi` restituisce due valori: il numero e un **errore** (`nil` se è andato tutto bene).

# Esempio
```go
n, err := strconv.Atoi("12")
fmt.Println(n*2, err)
```

# Esercizio
Scrivi `SommaTesto(s string) int`: somma i numeri separati da spazi in `s`, **ignorando** le parole che non sono numeri.

# Codice
```go
package main

import (
	"fmt"
	"strconv"
	"strings"
)

func SommaTesto(s string) int {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(SommaTesto("3 mele e 4 pere"))
}
```

# Test
```go
eq("frase", SommaTesto("3 mele e 4 pere"), 7)
eq("negativi", SommaTesto("10 -2 x"), 8)
eq("niente", SommaTesto("nessun numero"), 0)
```

# Suggerimenti
1. `for _, p := range strings.Fields(s)`
2. `if n, err := strconv.Atoi(p); err == nil { t += n }`

# Soluzione
```go
package main

import (
	"fmt"
	"strconv"
	"strings"
)

func SommaTesto(s string) int {
	t := 0
	for _, p := range strings.Fields(s) {
		if n, err := strconv.Atoi(p); err == nil {
			t += n
		}
	}
	return t
}

func main() {
	fmt.Println(SommaTesto("3 mele e 4 pere"))
}
```
