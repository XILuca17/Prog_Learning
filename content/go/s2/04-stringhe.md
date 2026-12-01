---
title: Stringhe, byte e rune
type: fill
xp: 30
---

# Spiegazione
In Go una stringa è una sequenza di **byte** (UTF-8). Un carattere Unicode è una **rune** (`int32`):

```go
s := "città"
len(s)                       // 6: la "à" occupa 2 byte!
len([]rune(s))               // 5 caratteri
for i, r := range s { ... }  // range sulle stringhe dà le rune
```

Il pacchetto `strings` ha tutto il necessario: `ToUpper`, `Split`, `Join`, `Contains`, `Fields` (divide sugli spazi), `Repeat`, `TrimSpace`, `Builder` (per costruire stringhe in modo efficiente).

`strconv` converte: `Itoa(42)` → `"42"`, `Atoi("42")` → `42`.

# Esempio
```go
var b strings.Builder
for i := 0; i < 3; i++ {
	b.WriteString("ab")
}
fmt.Println(b.String())   // ababab
```

# Esercizio
Completa:

- `ContaCaratteri(s)` → il numero di caratteri (non di byte)
- `Rovescia(s)` → la stringa al contrario, che funzioni anche con le lettere accentate
- `Acronimo(s)` → le iniziali maiuscole delle parole (es. `"portable network graphics"` → `"PNG"`)

# Codice
```go
package main

import (
	"fmt"
	"strings"
)

func ContaCaratteri(s string) int {
	return len([]___(s))
}

func Rovescia(s string) string {
	r := []rune(s)
	for i, j := 0, len(r)-1; i < j; i, j = i+1, j-1 {
		r[i], r[j] = r[___], r[i]
	}
	return string(r)
}

func Acronimo(s string) string {
	var b strings.Builder
	for _, parola := range strings.___(s) {
		b.WriteString(strings.ToUpper(parola[:1]))
	}
	return b.___()
}

func main() {
	fmt.Println(Rovescia("città"))
}
```

# Test
```go
eq("caratteri", ContaCaratteri("città"), 5)
eq("rovescia", Rovescia("città"), "àttic")
eq("rovescia ascii", Rovescia("go!"), "!og")
eq("acronimo", Acronimo("portable network graphics"), "PNG")
eq("spazi multipli", Acronimo("  ciao   mondo "), "CM")
```

# Suggerimenti
1. Per contare i caratteri si converte in una slice di `rune`.
2. Nello scambio, `r[i]` prende il valore di `r[j]`.
3. `strings.Fields` divide sugli spazi (anche multipli); il Builder restituisce il testo con `String()`.

# Soluzione
```go
package main

import (
	"fmt"
	"strings"
)

func ContaCaratteri(s string) int {
	return len([]rune(s))
}

func Rovescia(s string) string {
	r := []rune(s)
	for i, j := 0, len(r)-1; i < j; i, j = i+1, j-1 {
		r[i], r[j] = r[j], r[i]
	}
	return string(r)
}

func Acronimo(s string) string {
	var b strings.Builder
	for _, parola := range strings.Fields(s) {
		b.WriteString(strings.ToUpper(parola[:1]))
	}
	return b.String()
}

func main() {
	fmt.Println(Rovescia("città"))
}
```
