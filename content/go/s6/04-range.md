---
title: "Scorrere: range"
type: code
xp: 25
---

# Spiegazione
`for i, v := range s` dà l'**indice** e il **valore**. Se uno non serve, si usa `_`:

```go
for i, nome := range nomi {
	fmt.Println(i+1, nome)
}
for _, v := range voti { ... }
```

# Esempio
```go
for i, c := range []string{"oro", "argento"} {
	fmt.Println(i+1, c)
}
```

# Esercizio
Scrivi `Posizione(lista []string, cercato string) int`: l'indice del primo elemento uguale a `cercato`, oppure -1.

# Codice
```go
package main

import "fmt"

func Posizione(lista []string, cercato string) int {
	// scrivi qui
	return -2
}

func main() {
	fmt.Println(Posizione([]string{"a", "b"}, "b"))
}
```

# Test
```go
eq("trovato", Posizione([]string{"re", "elfo", "orco"}, "orco"), 2)
eq("assente", Posizione([]string{"re"}, "drago"), -1)
```

# Suggerimenti
1. `for i, v := range lista`
2. Appena lo trovi, `return i`.

# Soluzione
```go
package main

import "fmt"

func Posizione(lista []string, cercato string) int {
	for i, v := range lista {
		if v == cercato {
			return i
		}
	}
	return -1
}

func main() {
	fmt.Println(Posizione([]string{"a", "b"}, "b"))
}
```
