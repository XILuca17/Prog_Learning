---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene.

# Esempio
```go
package main

import "fmt"

func main() {
	// scrivi qui
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```go
package main

import (
	"fmt"
	"strings"
)

// scrivi qui le funzioni

func main() {
	fmt.Println(strings.ToUpper("pergamene"))
}
```

# Fase 1
Scrivi `Acronimo(frase string) string`: le iniziali delle parole, in maiuscolo.

# Test 1
```go
eq("PNG", Acronimo("portable network graphics"), "PNG")
eq("spazi", Acronimo("  ciao  mondo "), "CM")
```

# Suggerimenti 1
1. `strings.Fields(frase)` e `p[:1]` di ogni parola.
2. Alla fine `strings.ToUpper`.

# Fase 2
Scrivi `Palindroma(s string) bool`: vera se, senza spazi e in minuscolo, si legge uguale al contrario.

# Test 2
```go
eq("anna", Palindroma("Anna"), true)
eq("frase", Palindroma("I topi non avevano nipoti"), true)
eq("no", Palindroma("pixel"), false)
```

# Suggerimenti 2
1. `p := strings.ReplaceAll(strings.ToLower(s), " ", "")`
2. Confronta le rune dai due lati, o usa una funzione che rovescia.

# Fase 3
Scrivi `Censura(frase, parola string) string`: ogni occorrenza della parola diventa tanti `*` quante sono le sue lettere.

# Test 3
```go
eq("bug", Censura("un bug e un altro bug", "bug"), "un *** e un altro ***")
eq("niente", Censura("tutto ok", "bug"), "tutto ok")
```

# Suggerimenti 3
1. `strings.ReplaceAll(frase, parola, ...)`
2. `strings.Repeat("*", len([]rune(parola)))`

# Suggerimenti
1. `strings.Fields(frase)` e `p[:1]` di ogni parola.
2. Alla fine `strings.ToUpper`.

# Soluzione
```go
package main

import (
	"fmt"
	"strings"
)

func Acronimo(frase string) string {
	var b strings.Builder
	for _, p := range strings.Fields(frase) {
		b.WriteString(p[:1])
	}
	return strings.ToUpper(b.String())
}

func Palindroma(s string) bool {
	r := []rune(strings.ReplaceAll(strings.ToLower(s), " ", ""))
	for i, j := 0, len(r)-1; i < j; i, j = i+1, j-1 {
		if r[i] != r[j] {
			return false
		}
	}
	return true
}

func Censura(frase, parola string) string {
	return strings.ReplaceAll(frase, parola, strings.Repeat("*", len([]rune(parola))))
}

func main() {
	fmt.Println(Acronimo("portable network graphics"))
}
```
