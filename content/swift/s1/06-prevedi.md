---
title: "Leggere il codice"
type: predict
xp: 20
---

# Spiegazione
Ricorda: tra interi `/` è intera; `print(x, terminator: "")` non va a capo; un `Double` si stampa sempre con il punto (`3.0`).

# Esempio
```swift
print("a", terminator: "")
print("b")
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```swift
let x = 7
let y = 2
print(x / y)
print(x % y)
print(Double(x) / Double(y))
print("\(x) + \(y) = \(x + y)")
print(x > y)
print(Double(y))
print("A", terminator: "")
print("B")
```

# Suggerimenti
1. `Double(7) / Double(2)` fa 3.5.
2. `Double(2)` si stampa `2.0`.

# Soluzione
```
3
1
3.5
7 + 2 = 9
true
2.0
AB
```
