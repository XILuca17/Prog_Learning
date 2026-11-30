---
title: Array e closure
type: fill
xp: 25
---

# Spiegazione
Gli array Swift hanno un tipo: `[Int]`, `[String]`…

```swift
var numeri = [3, 1, 4]
numeri.append(1)
numeri.count        // 4
```

Le **closure** sono funzioni brevi tra graffe; `$0` è il primo argomento:

```swift
numeri.filter { $0 > 2 }      // [3, 4]
numeri.map { $0 * 10 }        // [30, 10, 40, 10]
numeri.reduce(0, +)           // 9
numeri.sorted()               // [1, 1, 3, 4]
```

# Esempio
```swift
let nomi = ["ada", "bob"]
print(nomi.map { $0.uppercased() })   // ["ADA", "BOB"]
```

# Esercizio
Completa `sommaQuadratiDispari(_:)`: prende solo i numeri **dispari**, li eleva al quadrato e li somma.

# Codice
```swift
func sommaQuadratiDispari(_ numeri: [Int]) -> Int {
    return numeri
        .___ { $0 % 2 != 0 }
        .___ { $0 * $0 }
        .reduce(___, +)
}
```

# Test
```swift
eq("1..5", sommaQuadratiDispari([1, 2, 3, 4, 5]), 35)
eq("solo pari", sommaQuadratiDispari([2, 4]), 0)
eq("negativi", sommaQuadratiDispari([-3, 2]), 9)
```

# Suggerimenti
1. Per tenere solo alcuni elementi: `filter`; per trasformarli: `map`.
2. La somma parte da `0`.

# Soluzione
```swift
func sommaQuadratiDispari(_ numeri: [Int]) -> Int {
    return numeri
        .filter { $0 % 2 != 0 }
        .map { $0 * $0 }
        .reduce(0, +)
}
```
