---
title: "Almeno una volta: repeat-while"
type: code
xp: 25
---

# Spiegazione
`repeat { ... } while condizione` esegue il blocco **almeno una volta**:

```swift
var n = 0
repeat {
    n += 1
} while n < 3
```

# Esempio
```swift
let x = 10
repeat {
    print("eseguito")
} while x < 5
```

# Esercizio
Completa `sommaCifre(_ numero: Int)` con un `repeat-while` (per 0 dà 0).

# Codice
```swift
func sommaCifre(_ numero: Int) -> Int {
    // scrivi qui
    return -1
}
```

# Test
```swift
eq("2024", sommaCifre(2024), 8)
eq("999", sommaCifre(999), 27)
eq("0", sommaCifre(0), 0)
```

# Suggerimenti
1. Copia il parametro in un `var n`.
2. `s += n % 10` poi `n /= 10`.

# Soluzione
```swift
func sommaCifre(_ numero: Int) -> Int {
    var n = numero
    var s = 0
    repeat {
        s += n % 10
        n /= 10
    } while n > 0
    return s
}
```
