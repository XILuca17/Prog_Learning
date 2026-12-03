---
title: "Più risultati: tuple"
type: code
xp: 25
---

# Spiegazione
Una funzione può restituire **più valori** insieme in una **tupla**, anche con i nomi:

```swift
func dividi(_ a: Int, _ b: Int) -> (quoziente: Int, resto: Int) {
    return (a / b, a % b)
}
let r = dividi(17, 5)
r.quoziente    // 3
let (q, resto) = dividi(17, 5)   // si possono separare
```

# Esempio
```swift
let punto = (x: 3, y: 4)
print(punto.x + punto.y)
```

# Esercizio
Scrivi `minMax(_ v: [Int]) -> (min: Int, max: Int)` con un ciclo.

# Codice
```swift
func minMax(_ v: [Int]) -> (min: Int, max: Int) {
    // scrivi qui
    return (0, 0)
}
```

# Test
```swift
let mm = minMax([4, -2, 9, 3])
eq("min", mm.min, -2)
eq("max", mm.max, 9)
let (a, b) = minMax([7])
eq("uno solo", a + b, 14)
```

# Suggerimenti
1. Parti dal primo elemento per entrambi.
2. `return (lo, hi)`

# Soluzione
```swift
func minMax(_ v: [Int]) -> (min: Int, max: Int) {
    var lo = v[0]
    var hi = v[0]
    for x in v {
        if x < lo { lo = x }
        if x > hi { hi = x }
    }
    return (lo, hi)
}
```
