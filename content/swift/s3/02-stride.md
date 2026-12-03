---
title: "Passi: stride"
type: code
xp: 25
---

# Spiegazione
Per contare a passi diversi da 1 c'è `stride`:

```swift
for i in stride(from: 0, through: 10, by: 2) { }   // 0, 2, ... 10
for i in stride(from: 5, to: 0, by: -1) { }        // 5, 4, 3, 2, 1
```

Un **accumulatore** raccoglie il risultato giro dopo giro.

# Esempio
```swift
var somma = 0
for i in 1...10 {
    somma += i
}
print(somma)
```

# Esercizio
Completa `sommaPari(_ n: Int)`: la somma dei pari da 2 a n, usando `stride`.

# Codice
```swift
func sommaPari(_ n: Int) -> Int {
    // scrivi qui
    return -1
}
```

# Test
```swift
eq("fino a 10", sommaPari(10), 30)
eq("fino a 7", sommaPari(7), 12)
eq("fino a 1", sommaPari(1), 0)
```

# Suggerimenti
1. `stride(from: 2, through: n, by: 2)`
2. Parti da `var totale = 0`.

# Soluzione
```swift
func sommaPari(_ n: Int) -> Int {
    var totale = 0
    for i in stride(from: 2, through: n, by: 2) {
        totale += i
    }
    return totale
}
```
