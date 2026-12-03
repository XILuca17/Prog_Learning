---
title: "Array"
type: code
xp: 25
---

# Spiegazione
Un **array** è una lista ordinata. Gli indici partono da 0:

```swift
let voti = [7, 9, 6]
voti[0]         // 7
voti.count      // 3
voti.isEmpty    // false
voti.last       // 6 (opzionale)
```

# Esempio
```swift
let n = [4, 8, 15]
print(n[1] + n[2])
```

# Esercizio
Completa `ultimo(_ v: [Int])`: l'ultimo elemento, oppure -1 se l'array è vuoto.

# Codice
```swift
func ultimo(_ v: [Int]) -> Int {
    // scrivi qui
    return 0
}
```

# Test
```swift
eq("tre", ultimo([4, 8, 15]), 15)
eq("vuoto", ultimo([]), -1)
```

# Suggerimenti
1. `v.isEmpty`
2. L'ultimo è `v[v.count - 1]` (oppure `v.last ?? -1`).

# Soluzione
```swift
func ultimo(_ v: [Int]) -> Int {
    if v.isEmpty {
        return -1
    }
    return v[v.count - 1]
}
```
