---
title: "Creare una mappa"
type: code
xp: 25
---

# Spiegazione
Una **mappa** associa chiavi e valori dello stesso tipo: `map[string]int`.

```go
prezzi := map[string]int{"spada": 50, "arco": 70}
prezzi["scudo"] = 30      // aggiunge
prezzi["spada"] += 5      // modifica
fmt.Println(len(prezzi))  // 3
```

Una mappa vuota si crea con `map[string]int{}` o `make(map[string]int)`.

# Esempio
```go
capitali := map[string]string{"Italia": "Roma"}
capitali["Francia"] = "Parigi"
fmt.Println(capitali["Francia"])
```

# Esercizio
Scrivi `Drago() map[string]int`: crea la mappa con `"vita": 100` e `"forza": 12`, poi togli 30 alla vita e aggiungi `"livello": 5`; restituiscila.

# Codice
```go
package main

import "fmt"

func Drago() map[string]int {
	// scrivi qui
	return nil
}

func main() {
	fmt.Println(Drago())
}
```

# Test
```go
eq("drago", Drago(), map[string]int{"vita": 70, "forza": 12, "livello": 5})
```

# Suggerimenti
1. `d := map[string]int{"vita": 100, "forza": 12}`
2. `d["vita"] -= 30` e `d["livello"] = 5`.

# Soluzione
```go
package main

import "fmt"

func Drago() map[string]int {
	d := map[string]int{"vita": 100, "forza": 12}
	d["vita"] -= 30
	d["livello"] = 5
	return d
}

func main() {
	fmt.Println(Drago())
}
```
