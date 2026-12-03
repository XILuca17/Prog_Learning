---
title: "Il pacchetto strings"
type: code
xp: 25
---

# Spiegazione
Il pacchetto `strings` ha tutto per lavorare con il testo:

```go
strings.ToUpper("ciao")             // "CIAO"
strings.TrimSpace("  ciao ")        // "ciao"
strings.Contains("banana", "nan")   // true
strings.Repeat("ah", 3)             // "ahahah"
strings.Count("banana", "a")        // 3
```

# Esempio
```go
fmt.Println(strings.ToUpper(strings.TrimSpace("  drago  ")))
```

# Esercizio
Scrivi `Pulisci(nome string) string`: toglie gli spazi ai lati e mette tutto in minuscolo, tranne la **prima lettera** in maiuscolo (`"  aDA "` → `"Ada"`; il nome non è vuoto).

# Codice
```go
package main

import (
	"fmt"
	"strings"
)

func Pulisci(nome string) string {
	// scrivi qui
	return ""
}

func main() {
	fmt.Println(Pulisci("  aDA "))
}
```

# Test
```go
eq("aDA", Pulisci("  aDA "), "Ada")
eq("bob", Pulisci("bob"), "Bob")
```

# Suggerimenti
1. Prima `strings.TrimSpace`, poi `strings.ToLower`.
2. `strings.ToUpper(s[:1]) + s[1:]`

# Soluzione
```go
package main

import (
	"fmt"
	"strings"
)

func Pulisci(nome string) string {
	s := strings.ToLower(strings.TrimSpace(nome))
	return strings.ToUpper(s[:1]) + s[1:]
}

func main() {
	fmt.Println(Pulisci("  aDA "))
}
```
