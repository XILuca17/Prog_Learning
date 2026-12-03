---
title: "Lunghezza e pezzi"
type: code
xp: 25
---

# Spiegazione
`len(s)` dà la lunghezza in **byte**; `s[a:b]` prende un pezzo (da a incluso a b escluso). Per le lettere senza accenti un byte è una lettera.

```go
s := "pixel"
len(s)     // 5
s[0:3]     // "pix"
s[3:]      // "el"
s[:2]      // "pi"
```

# Esempio
```go
s := "Leonardo"
fmt.Println(len(s), s[:3], s[len(s)-2:])
```

# Esercizio
Scrivi `Codice(nome string) string`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).

# Codice
```go
package main

import "fmt"

func Codice(nome string) string {
	// scrivi qui
	return ""
}

func main() {
	fmt.Println(Codice("Leonardo"))
}
```

# Test
```go
eq("Leonardo", Codice("Leonardo"), "Leodo")
eq("Pixel", Codice("Pixel"), "Pixel")
```

# Suggerimenti
1. Le prime 3: `nome[:3]`.
2. Le ultime 2: `nome[len(nome)-2:]`.

# Soluzione
```go
package main

import "fmt"

func Codice(nome string) string {
	return nome[:3] + nome[len(nome)-2:]
}

func main() {
	fmt.Println(Codice("Leonardo"))
}
```
