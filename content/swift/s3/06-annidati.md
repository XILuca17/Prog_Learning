---
title: "Cicli annidati"
type: code
xp: 25
---

# Spiegazione
```swift
for r in 1...2 {
    for c in 1...3 {
        print(r * c, terminator: " ")
    }
    print()
}
```

# Esempio
```swift
for i in 1...3 {
    print(String(repeating: "*", count: i))
}
```

# Esercizio
Stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati** (senza `String(repeating:)`).

# Codice
```swift
// scrivi qui
```

# Output atteso
```
****
***
**
*
```

# Suggerimenti
1. Il ciclo esterno: `stride(from: 4, through: 1, by: -1)`.
2. Quello interno stampa `*` con `terminator: ""`.

# Soluzione
```swift
for r in stride(from: 4, through: 1, by: -1) {
    for _ in 1...r {
        print("*", terminator: "")
    }
    print()
}
```
