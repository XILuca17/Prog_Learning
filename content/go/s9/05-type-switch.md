---
title: "Che tipo è? type switch"
type: code
xp: 25
---

# Spiegazione
Una variabile di tipo `interface{}` (o `any`) può contenere **qualsiasi** valore. Un **type switch** scopre che tipo c'è dentro:

```go
func Descrivi(v any) string {
	switch x := v.(type) {
	case int:
		return fmt.Sprintf("intero %d", x)
	case string:
		return "testo " + x
	default:
		return "altro"
	}
}
```

# Esempio
```go
var v any = 3.5
if f, ok := v.(float64); ok {
	fmt.Println("decimale", f)
}
```

# Esercizio
Scrivi `Peso(v any) int`: per un `int` il valore stesso, per una `string` la sua lunghezza, per un `bool` 1 se vero e 0 se falso, per una `[]int` la somma, per tutto il resto -1.

# Codice
```go
package main

import "fmt"

func Peso(v any) int {
	// scrivi qui
	return 0
}

func main() {
	fmt.Println(Peso("ciao"))
}
```

# Test
```go
eq("int", Peso(7), 7)
eq("string", Peso("ciao"), 4)
eq("bool", Peso(true), 1)
eq("falso", Peso(false), 0)
eq("slice", Peso([]int{1, 2, 3}), 6)
eq("altro", Peso(2.5), -1)
```

# Suggerimenti
1. `switch x := v.(type) {`
2. In ogni `case`, `x` ha già il tipo giusto.

# Soluzione
```go
package main

import "fmt"

func Peso(v any) int {
	switch x := v.(type) {
	case int:
		return x
	case string:
		return len(x)
	case bool:
		if x {
			return 1
		}
		return 0
	case []int:
		t := 0
		for _, n := range x {
			t += n
		}
		return t
	default:
		return -1
	}
}

func main() {
	fmt.Println(Peso("ciao"))
}
```
