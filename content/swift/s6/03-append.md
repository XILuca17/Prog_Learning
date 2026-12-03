---
title: "Aggiungere: append"
type: code
xp: 25
---

# Spiegazione
Un array dichiarato con `var` si può modificare:

```swift
var zaino: [String] = []
zaino.append("spada")
zaino += ["mappa", "corda"]
```

# Esempio
```swift
var n = [1, 2]
n.append(3)
print(n)
```

# Esercizio
Completa `pari(_ numeri: [Int])`: un nuovo array con i soli pari (con un ciclo e `append`).

# Codice
```swift
func pari(_ numeri: [Int]) -> [Int] {
    // scrivi qui
    return numeri
}
```

# Test
```swift
eq("pari", pari([1, 2, 3, 4, 6]), [2, 4, 6])
eq("nessuno", pari([1, 3]), [])
```

# Suggerimenti
1. `var r: [Int] = []`
2. `r.append(n)` se è pari.

# Soluzione
```swift
func pari(_ numeri: [Int]) -> [Int] {
    var r: [Int] = []
    for n in numeri {
        if n % 2 == 0 {
            r.append(n)
        }
    }
    return r
}
```
