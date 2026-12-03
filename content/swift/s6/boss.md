---
title: "Boss: il quartiermastro"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro gestisce l'inventario della nave.

# Esempio
```swift
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```swift
// scrivi qui le funzioni
```

# Fase 1
Scrivi `media(_ v: [Int]) -> Double` (0 se vuoto).

# Test 1
```swift
eq("media", media([6, 7, 8, 10]), 7.75)
eq("vuoto", media([]), 0.0)
```

# Suggerimenti 1
1. `v.isEmpty`
2. Somma e dividi con `Double(...)`.

# Fase 2
Aggiungi `conta(_ v: [Int], _ x: Int) -> Int`.

# Test 2
```swift
eq("tre 1", conta([1, 3, 1, 1], 1), 3)
eq("nessuno", conta([2], 9), 0)
```

# Suggerimenti 2
1. Un ciclo e un contatore.
2. Confronta `n == x`.

# Fase 3
Aggiungi `unisciOrdinate(_ a: [Int], _ b: [Int]) -> [Int]`: tutti gli elementi, ordinati.

# Test 3
```swift
eq("unite", unisciOrdinate([5, 1], [3, 9]), [1, 3, 5, 9])
```

# Suggerimenti 3
1. `a + b` unisce due array.
2. Poi `.sorted()`.

# Suggerimenti
1. `v.isEmpty`
2. Somma e dividi con `Double(...)`.

# Soluzione
```swift
func media(_ v: [Int]) -> Double {
    if v.isEmpty { return 0 }
    var s = 0
    for x in v { s += x }
    return Double(s) / Double(v.count)
}

func conta(_ v: [Int], _ x: Int) -> Int {
    var c = 0
    for n in v where n == x {
        c += 1
    }
    return c
}

func unisciOrdinate(_ a: [Int], _ b: [Int]) -> [Int] {
    return (a + b).sorted()
}
```
