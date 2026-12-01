---
title: Generici
type: bug
xp: 35
---

# Spiegazione
Dalla versione 1.18 Go ha i **generici**: funzioni e tipi con **parametri di tipo** tra parentesi quadre.

```go
func Filtra[T any](s []T, f func(T) bool) []T {
	var r []T
	for _, x := range s {
		if f(x) {
			r = append(r, x)
		}
	}
	return r
}

type Numero interface {
	~int | ~int64 | ~float64      // vincolo: solo questi tipi
}

func Somma[T Numero](s []T) T {
	var t T
	for _, x := range s {
		t += x
	}
	return t
}
```

- `any` accetta qualsiasi tipo; `comparable` i tipi confrontabili con `==` (necessario per le chiavi delle mappe)
- anche i tipi possono essere generici: `type Pila[T any] struct { el []T }`
- quando ci sono più parametri si possono indicare esplicitamente: `Mappa[int, string](...)`

# Esempio
```go
type Coppia[K comparable, V any] struct {
	Chiave K
	Valore V
}
```

# Esercizio
Il generico `Massimo` deve restituire il valore più grande di una slice (e `false` se è vuota) e funzionare con interi, decimali e stringhe; `Conta` deve contare le occorrenze di ogni elemento. Il codice non funziona: correggilo.

# Codice
```go
package main

import "fmt"

type Ordinabile interface {
	~int | ~float64
}

func Massimo[T Ordinabile](s []T) (T, bool) {
	var zero T
	if len(s) == 0 {
		return zero, false
	}
	m := s[0]
	for _, x := range s {
		if x < m {
			m = x
		}
	}
	return m, true
}

func Conta[T any](s []T) map[T]int {
	c := map[T]int{}
	for _, x := range s {
		c[x]++
	}
	return c
}

func main() {
	fmt.Println(Massimo([]int{3, 9, 2}))
}
```

# Test
```go
m, ok := Massimo([]int{3, 9, 2})
eq("massimo intero", m, 9)
check("ok", ok, "con valori deve restituire true")
f, _ := Massimo([]float64{1.5, -2})
eq("massimo decimale", f, 1.5)
s, _ := Massimo([]string{"pera", "mela", "uva"})
eq("massimo stringa", s, "uva")
_, ok = Massimo([]int{})
check("vuota", !ok, "con la slice vuota deve restituire false")
eq("conta", Conta([]string{"a", "b", "a"}), map[string]int{"a": 2, "b": 1})
```

# Suggerimenti
1. Per funzionare anche con le stringhe il vincolo deve includere `~string`.
2. Per trovare il massimo bisogna aggiornare `m` quando si trova un valore **più grande**.
3. Le chiavi di una mappa devono essere confrontabili: il vincolo di `Conta` deve essere `comparable`, non `any`.

# Soluzione
```go
package main

import "fmt"

type Ordinabile interface {
	~int | ~float64 | ~string
}

func Massimo[T Ordinabile](s []T) (T, bool) {
	var zero T
	if len(s) == 0 {
		return zero, false
	}
	m := s[0]
	for _, x := range s {
		if x > m {
			m = x
		}
	}
	return m, true
}

func Conta[T comparable](s []T) map[T]int {
	c := map[T]int{}
	for _, x := range s {
		c[x]++
	}
	return c
}

func main() {
	fmt.Println(Massimo([]int{3, 9, 2}))
}
```
