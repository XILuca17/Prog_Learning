---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
```swift
var n = 1
while n < 100 {
    n *= 2
}
```

# Esempio
```swift
var vite = 3
while vite > 0 {
    print(vite)
    vite -= 1
}
```

# Esercizio
Completa `anniPerRaddoppio(_ iniziali: Double)`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?

# Codice
```swift
func anniPerRaddoppio(_ iniziali: Double) -> Int {
    // scrivi qui
    return 0
}
```

# Test
```swift
eq("da 100", anniPerRaddoppio(100), 8)
eq("da 1", anniPerRaddoppio(1), 8)
```

# Suggerimenti
1. I parametri non si modificano: copia in un `var soldi`.
2. In Swift non c'è `++`: usa `anni += 1`.

# Soluzione
```swift
func anniPerRaddoppio(_ iniziali: Double) -> Int {
    var soldi = iniziali
    var anni = 0
    while soldi < iniziali * 2 {
        soldi *= 1.1
        anni += 1
    }
    return anni
}
```
