---
title: "Scorrere con gli indici"
type: code
xp: 25
---

# Spiegazione
```swift
for v in voti { print(v) }
for i in 0..<voti.count { print(i, voti[i]) }
for (i, v) in voti.enumerated() { print(i, v) }
```

# Esempio
```swift
let zaino = ["spada", "mappa"]
for (i, o) in zaino.enumerated() {
    print("\(i + 1). \(o)")
}
```

# Esercizio
Completa `posizioniPari(_ v: [Int])`: la somma degli elementi nelle posizioni pari (0, 2, 4…), usando `enumerated()`.

# Codice
```swift
func posizioniPari(_ v: [Int]) -> Int {
    // scrivi qui
    return -1
}
```

# Test
```swift
eq("cinque", posizioniPari([10, 1, 20, 2, 30]), 60)
eq("vuoto", posizioniPari([]), 0)
```

# Suggerimenti
1. `for (i, x) in v.enumerated()`
2. Somma solo se `i % 2 == 0`.

# Soluzione
```swift
func posizioniPari(_ v: [Int]) -> Int {
    var s = 0
    for (i, x) in v.enumerated() {
        if i % 2 == 0 {
            s += x
        }
    }
    return s
}
```
