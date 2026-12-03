---
title: "Il primo programma"
type: code
xp: 25
---

# Spiegazione
Ogni programma Go inizia con `package main` e parte dalla funzione `main`. Per stampare si usa il pacchetto `fmt`, importato con `import`:

```go
package main

import "fmt"

func main() {
	fmt.Println("Ciao!")
}
```

`fmt.Println` stampa i valori separati da spazi e va a capo.

# Esempio
```go
fmt.Println("Benvenuto in PixelCode")
fmt.Println("Punti:", 42)
```

# Esercizio
Dentro `main`, stampa esattamente la riga `Ciao, mondo!`

# Codice
```go
package main

import "fmt"

func main() {
	// scrivi qui
}
```

# Test
```go
check("stampa Ciao, mondo!", OUTPUT == "Ciao, mondo!\n", "atteso: Ciao, mondo!")
```

# Suggerimenti
1. `fmt.Println("Ciao, mondo!")` dentro le graffe di `main`.
2. Attenzione a maiuscole e punteggiatura.

# Soluzione
```go
package main

import "fmt"

func main() {
	fmt.Println("Ciao, mondo!")
}
```
