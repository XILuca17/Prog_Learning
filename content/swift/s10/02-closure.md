---
title: "Closure"
type: code
xp: 25
---

# Spiegazione
Una **closure** è una funzione scritta al volo tra `{ }`. Il tipo di una funzione si scrive `(Int) -> Int`; `$0` è il primo argomento:

```swift
let doppio: (Int) -> Int = { x in x * 2 }
let triplo: (Int) -> Int = { $0 * 3 }
doppio(5)    // 10

func applica(_ n: Int, _ f: (Int) -> Int) -> Int { f(n) }
applica(4) { $0 + 1 }   // 5
```

# Esempio
```swift
let quadrato = { (x: Int) in x * x }
print(quadrato(9))
```

# Esercizio
Scrivi `moltiplicatore(_ k: Int) -> (Int) -> Int` che restituisce una closure, e `applicaNVolte(_ x: Int, _ n: Int, _ f: (Int) -> Int) -> Int` che applica `f` n volte.

# Codice
```swift
// scrivi qui le funzioni
```

# Test
```swift
eq("triplo", moltiplicatore(3)(5), 15)
eq("tre volte +2", applicaNVolte(1, 3) { $0 + 2 }, 7)
eq("raddoppi", applicaNVolte(1, 10, moltiplicatore(2)), 1024)
```

# Suggerimenti
1. `return { $0 * k }`
2. `for _ in 0..<n { r = f(r) }`

# Soluzione
```swift
func moltiplicatore(_ k: Int) -> (Int) -> Int {
    return { $0 * k }
}

func applicaNVolte(_ x: Int, _ n: Int, _ f: (Int) -> Int) -> Int {
    var r = x
    for _ in 0..<n {
        r = f(r)
    }
    return r
}
```
