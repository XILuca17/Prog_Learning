---
title: Stringer e costanti iota
type: order
xp: 30
---

# Spiegazione
Le costanti numerate si creano con `iota`, che parte da 0 e aumenta di 1 a ogni riga del blocco `const`:

```go
type Giorno int

const (
	Lunedi Giorno = iota   // 0
	Martedi                // 1
	Mercoledi              // 2
)
```

Se un tipo ha il metodo `String() string` implementa `fmt.Stringer`, e `fmt.Println` lo usa automaticamente per stamparlo:

```go
func (g Giorno) String() string {
	return [...]string{"lunedì", "martedì", "mercoledì"}[g]
}
fmt.Println(Martedi)   // martedì
```

# Esempio
```go
const (
	_  = iota             // salta lo 0
	KB = 1 << (10 * iota) // 1024
	MB                    // 1048576
)
```

# Esercizio
Riordina le righe: il tipo `Rarita` con le costanti `Comune`, `Rara`, `Leggendaria` (0, 1, 2) e il metodo `String()` che restituisce `"comune"`, `"rara"`, `"leggendaria"`.

# Codice
```go
package main

type Rarita int

const (
	Comune Rarita = iota
	Rara
	Leggendaria
)

func (r Rarita) String() string {
	nomi := []string{"comune", "rara", "leggendaria"}
	return nomi[r]
}
```

# Test
```go
eq("valori", []int{int(Comune), int(Rara), int(Leggendaria)}, []int{0, 1, 2})
eq("stringer", pcfmt.Sprint(Leggendaria), "leggendaria")
eq("string", Rara.String(), "rara")
```

# Suggerimenti
1. Dopo `package main` viene la dichiarazione del tipo, poi il blocco `const`.
2. Nel blocco `const` solo la prima riga ha `= iota`.
3. Il metodo `String` viene per ultimo.

# Soluzione
```go
package main

type Rarita int

const (
	Comune Rarita = iota
	Rara
	Leggendaria
)

func (r Rarita) String() string {
	nomi := []string{"comune", "rara", "leggendaria"}
	return nomi[r]
}
```
