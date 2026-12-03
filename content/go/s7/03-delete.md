---
title: "Togliere: delete"
type: code
xp: 25
---

# Spiegazione
`delete(m, chiave)` toglie una chiave (se non c'è, non succede niente). Le mappe si passano "per riferimento": una funzione che le modifica cambia l'originale.

```go
delete(prezzi, "spada")
```

# Esempio
```go
m := map[string]int{"a": 1, "b": 2}
delete(m, "a")
fmt.Println(len(m))
```

# Esercizio
Scrivi `Vendi(inventario map[string]int, oggetto string) bool`: se l'oggetto c'è ne toglie uno (e cancella la chiave quando arriva a 0) e restituisce `true`; altrimenti `false`.

# Codice
```go
package main

import "fmt"

func Vendi(inventario map[string]int, oggetto string) bool {
	// scrivi qui
	return false
}

func main() {
	inv := map[string]int{"mela": 2}
	fmt.Println(Vendi(inv, "mela"), inv)
}
```

# Test
```go
inv := map[string]int{"mela": 2, "pera": 1}
check("venduta mela", Vendi(inv, "mela"))
eq("una mela", inv["mela"], 1)
check("venduta pera", Vendi(inv, "pera"))
_, c := inv["pera"]
check("pera cancellata", !c, "a 0 la chiave va tolta con delete")
check("niente arco", !Vendi(inv, "arco"))
```

# Suggerimenti
1. `n, ok := inventario[oggetto]`
2. Se `n <= 1` usa `delete`, altrimenti `inventario[oggetto] = n - 1`.

# Soluzione
```go
package main

import "fmt"

func Vendi(inventario map[string]int, oggetto string) bool {
	n, ok := inventario[oggetto]
	if !ok {
		return false
	}
	if n <= 1 {
		delete(inventario, oggetto)
	} else {
		inventario[oggetto] = n - 1
	}
	return true
}

func main() {
	inv := map[string]int{"mela": 2}
	fmt.Println(Vendi(inv, "mela"), inv)
}
```
