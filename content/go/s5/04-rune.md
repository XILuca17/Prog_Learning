---
title: "Lettere vere: rune"
type: code
xp: 25
---

# Spiegazione
Le lettere accentate occupano **più byte**: `len("città")` è 6! Per contare le lettere si usano le **rune** (i caratteri Unicode). `range` su una stringa dà proprio le rune:

```go
for i, r := range "città" {
	fmt.Println(i, string(r))
}
len([]rune("città"))   // 5
```

Una singola runa si scrive tra apici: `'a'`.

# Esempio
```go
parola := "perché"
fmt.Println(len(parola), len([]rune(parola)))
```

# Esercizio
Scrivi `Vocali(s string) int`: quante vocali (`aeiou`, minuscole, anche accentate `àèéìòù`) contiene, scorrendo le rune con `range` e usando `strings.ContainsRune`.

# Codice
```go
package main

import (
	"fmt"
	"strings"
)

func Vocali(s string) int {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(Vocali("perché"))
}
```

# Test
```go
eq("perché", Vocali("perché"), 2)
eq("città", Vocali("città"), 2)
eq("brr", Vocali("brr"), 0)
```

# Suggerimenti
1. `for _, r := range s {`
2. `strings.ContainsRune("aeiouàèéìòù", r)`

# Soluzione
```go
package main

import (
	"fmt"
	"strings"
)

func Vocali(s string) int {
	n := 0
	for _, r := range s {
		if strings.ContainsRune("aeiouàèéìòù", r) {
			n++
		}
	}
	return n
}

func main() {
	fmt.Println(Vocali("perché"))
}
```
