---
title: "Spezzare e unire"
type: code
xp: 25
---

# Spiegazione
- `strings.Fields(s)` spezza sugli spazi (anche multipli) → `[]string`
- `strings.Split(s, ",")` spezza su un separatore
- `strings.Join(parti, "-")` unisce

```go
strings.Fields("  a  b c ")         // ["a" "b" "c"]
strings.Join([]string{"x", "y"}, ", ")  // "x, y"
```

# Esempio
```go
fmt.Println(strings.Split("rosso,verde,blu", ","))
```

# Esercizio
Scrivi `Slug(titolo string) string`: minuscolo e parole unite da trattini (`"Il Drago  Rosso"` → `"il-drago-rosso"`).

# Codice
```go
package main

import (
	"fmt"
	"strings"
)

func Slug(titolo string) string {
	// scrivi qui
	return ""
}

func main() {
	fmt.Println(Slug("Il Drago Rosso"))
}
```

# Test
```go
eq("titolo", Slug("Il Drago  Rosso"), "il-drago-rosso")
eq("spazi", Slug("  Bit Farm "), "bit-farm")
```

# Suggerimenti
1. `strings.Fields` ignora gli spazi in più.
2. `strings.Join(..., "-")`

# Soluzione
```go
package main

import (
	"fmt"
	"strings"
)

func Slug(titolo string) string {
	return strings.Join(strings.Fields(strings.ToLower(titolo)), "-")
}

func main() {
	fmt.Println(Slug("Il Drago Rosso"))
}
```
