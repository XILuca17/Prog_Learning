---
title: Slice e map
type: fill
xp: 25
---

# Spiegazione
Uno **slice** è una lista che può crescere:

```go
numeri := []int{3, 1, 4}
numeri = append(numeri, 1)   // aggiunge
fmt.Println(len(numeri))     // 4
```

Una **map** associa chiavi a valori:

```go
eta := map[string]int{"Ada": 36}
eta["Linus"] = 21
```

Si scorrono con `range`, che restituisce indice (o chiave) e valore:

```go
for i, n := range numeri { ... }
for nome, anni := range eta { ... }
```

Se non ti serve l'indice, usa il trattino basso: `for _, n := range numeri`.

# Esempio
```go
parole := []string{"go", "è", "go"}
conta := map[string]int{}
for _, p := range parole {
	conta[p]++
}
fmt.Println(conta["go"])  // 2
```

# Esercizio
Completa `Massimo(numeri []int) int`, che restituisce il valore più grande dello slice (lo slice non è mai vuoto).

# Codice
```go
package main

import "fmt"

func Massimo(numeri []int) int {
	max := numeri[___]
	for ___, n := ___ numeri {
		if n ___ max {
			max = n
		}
	}
	return max
}

func main() {
	fmt.Println(Massimo([]int{3, 9, 2}))
}
```

# Test
```go
eq("3, 9, 2", Massimo([]int{3, 9, 2}), 9)
eq("negativi", Massimo([]int{-5, -2, -9}), -2)
eq("un solo elemento", Massimo([]int{7}), 7)
eq("massimo in fondo", Massimo([]int{1, 2, 3, 40}), 40)
```

# Suggerimenti
1. Si parte dal primo elemento: indice `0`.
2. L'indice non serve: si usa `_`. Per scorrere lo slice serve la parola `range`.
3. Aggiorni il massimo quando trovi un numero **più grande**: `>`.

# Soluzione
```go
package main

import "fmt"

func Massimo(numeri []int) int {
	max := numeri[0]
	for _, n := range numeri {
		if n > max {
			max = n
		}
	}
	return max
}

func main() {
	fmt.Println(Massimo([]int{3, 9, 2}))
}
```
