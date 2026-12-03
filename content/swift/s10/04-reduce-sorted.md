---
title: "reduce e sorted(by:)"
type: code
xp: 25
---

# Spiegazione
- `reduce` combina tutti gli elementi in un solo valore, partendo da un valore iniziale
- `sorted(by:)` ordina con una closure che dice se `a` viene prima di `b`

```swift
[1, 2, 3].reduce(0, +)                 // 6
[1, 2, 3].reduce(0) { $0 + $1 * $1 }   // 14
parole.sorted { $0.count < $1.count }
```

# Esempio
```swift
print([4, 5, 6].reduce(1, *))
```

# Esercizio
Completa `sommaQuadrati(_ v: [Int])` con `reduce` e `perLunghezza(_ v: [String])` (ordinate per lunghezza e, a parità, alfabetiche).

# Codice
```swift
func sommaQuadrati(_ v: [Int]) -> Int {
    // scrivi qui
    return -1
}

func perLunghezza(_ v: [String]) -> [String] {
    // scrivi qui
    return v
}
```

# Test
```swift
eq("quadrati", sommaQuadrati([1, 2, 3]), 14)
eq("vuoto", sommaQuadrati([]), 0)
eq("ordinate", perLunghezza(["orco", "re", "elfo", "su"]), ["re", "su", "elfo", "orco"])
```

# Suggerimenti
1. `v.reduce(0) { $0 + $1 * $1 }`
2. Se le lunghezze sono diverse confronta quelle, altrimenti `$0 < $1`.

# Soluzione
```swift
func sommaQuadrati(_ v: [Int]) -> Int {
    return v.reduce(0) { $0 + $1 * $1 }
}

func perLunghezza(_ v: [String]) -> [String] {
    return v.sorted { $0.count != $1.count ? $0.count < $1.count : $0 < $1 }
}
```
