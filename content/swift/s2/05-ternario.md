---
title: "L'operatore ternario"
type: code
xp: 25
---

# Spiegazione
`condizione ? a : b` vale `a` se la condizione è vera, altrimenti `b`:

```swift
let m = a > b ? a : b
let s = n % 2 == 0 ? "pari" : "dispari"
```

# Esempio
```swift
let n = 7
print(n % 2 == 0 ? "pari" : "dispari")
```

# Esercizio
Completa `massimo3(_ a: Int, _ b: Int, _ c: Int)` con l'operatore ternario (senza `max`).

# Codice
```swift
func massimo3(_ a: Int, _ b: Int, _ c: Int) -> Int {
    // scrivi qui
    return 0
}
```

# Test
```swift
eq("in mezzo", massimo3(3, 9, 4), 9)
eq("ultimo", massimo3(1, 2, 3), 3)
eq("primo", massimo3(5, 5, -1), 5)
```

# Suggerimenti
1. Prima il massimo tra `a` e `b`.
2. Poi confrontalo con `c`.

# Soluzione
```swift
func massimo3(_ a: Int, _ b: Int, _ c: Int) -> Int {
    let m = a > b ? a : b
    return m > c ? m : c
}
```
