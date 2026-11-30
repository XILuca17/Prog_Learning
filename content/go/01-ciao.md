---
title: package main
type: code
xp: 20
---

# Spiegazione
Ogni programma Go comincia così:

```go
package main

import "fmt"

func main() {
	fmt.Println("Ciao!")
}
```

- `package main` dice che è un programma eseguibile
- `import "fmt"` porta il pacchetto per stampare
- `func main()` è il punto da cui parte il programma
- `fmt.Println` stampa e va a capo; `fmt.Printf` stampa con un **formato**: `%d` per i numeri interi, `%s` per le stringhe, `\n` per andare a capo

# Esempio
```go
package main

import "fmt"

func main() {
	fmt.Println("Go!", 1+2)
	fmt.Printf("%s ha %d anni\n", "Gopher", 15)
}
```

# Esercizio
Completa `main` in modo che stampi:

```output
Benvenuto nel mondo Go
3 + 4 = 7
```

Per la seconda riga usa `fmt.Printf` con `%d`.

# Codice
```go
package main

import "fmt"

func main() {
	// scrivi qui
}
```

# Output atteso
```
Benvenuto nel mondo Go
3 + 4 = 7
```

# Suggerimenti
1. Prima riga: `fmt.Println("Benvenuto nel mondo Go")`.
2. Seconda riga: `fmt.Printf("%d + %d = %d\n", 3, 4, 3+4)`.

# Soluzione
```go
package main

import "fmt"

func main() {
	fmt.Println("Benvenuto nel mondo Go")
	fmt.Printf("%d + %d = %d\n", 3, 4, 3+4)
}
```
