---
title: Type switch e asserzioni
type: fill
xp: 30
---

# Spiegazione
Quando hai un valore di tipo interfaccia (per esempio `any`), puoi scoprire il suo tipo concreto:

```go
var v any = 42

n, ok := v.(int)      // asserzione di tipo: ok è false se v non è un int
if ok { fmt.Println(n + 1) }

switch x := v.(type) {   // type switch
case int:
	fmt.Println("intero", x)
case string:
	fmt.Println("testo lungo", len(x))
case nil:
	fmt.Println("niente")
default:
	fmt.Printf("altro: %T\n", x)
}
```

Senza il `, ok`, un'asserzione sbagliata provoca un **panic**.

# Esempio
```go
func descrivi(v any) string {
	if s, ok := v.(fmt.Stringer); ok {
		return s.String()      // il valore sa descriversi da solo
	}
	return fmt.Sprint(v)
}
```

# Esercizio
Completa `Descrivi(v any) string`: per gli `int` restituisce `"intero N"`, per le `string` `"testo di L caratteri"`, per le `[]int` `"lista di L numeri"`, per `nil` `"nulla"`, altrimenti `"sconosciuto"`. E `SommaInteri(valori []any) int`, che somma solo i valori di tipo `int`.

# Codice
```go
package main

import "fmt"

func Descrivi(v any) string {
	switch x := v.(___) {
	case int:
		return fmt.Sprintf("intero %d", x)
	case string:
		return fmt.Sprintf("testo di %d caratteri", len(x))
	case ___:
		return fmt.Sprintf("lista di %d numeri", len(x))
	case nil:
		return "nulla"
	___:
		return "sconosciuto"
	}
}

func SommaInteri(valori []any) int {
	tot := 0
	for _, v := range valori {
		if n, ok := v.(___); ok {
			tot += n
		}
	}
	return tot
}

func main() {
	fmt.Println(Descrivi(42))
}
```

# Test
```go
eq("intero", Descrivi(7), "intero 7")
eq("testo", Descrivi("ciao"), "testo di 4 caratteri")
eq("lista", Descrivi([]int{1, 2, 3}), "lista di 3 numeri")
eq("nil", Descrivi(nil), "nulla")
eq("altro", Descrivi(3.5), "sconosciuto")
eq("somma", SommaInteri([]any{1, "x", 2, 3.5, 10}), 13)
```

# Suggerimenti
1. Il type switch si scrive `v.(type)`.
2. Il tipo "slice di interi" è `[]int`; il caso "tutto il resto" è `default`.
3. Nell'asserzione di `SommaInteri` il tipo cercato è `int`.

# Soluzione
```go
package main

import "fmt"

func Descrivi(v any) string {
	switch x := v.(type) {
	case int:
		return fmt.Sprintf("intero %d", x)
	case string:
		return fmt.Sprintf("testo di %d caratteri", len(x))
	case []int:
		return fmt.Sprintf("lista di %d numeri", len(x))
	case nil:
		return "nulla"
	default:
		return "sconosciuto"
	}
}

func SommaInteri(valori []any) int {
	tot := 0
	for _, v := range valori {
		if n, ok := v.(int); ok {
			tot += n
		}
	}
	return tot
}

func main() {
	fmt.Println(Descrivi(42))
}
```
