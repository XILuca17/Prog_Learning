---
title: "Ordinare"
type: code
xp: 25
---

# Spiegazione
- `v.sorted()` restituisce un **nuovo** array ordinato; `v.sorted(by: >)` decrescente
- `v.sort()` ordina sul posto (serve un `var`)
- `Array(v.prefix(3))` prende i primi 3

# Esempio
```swift
let v = [5, 20, 3]
print(v.sorted(), v)
```

# Esercizio
Completa `podio(_ punteggi: [Int])`: i 3 punteggi più alti, dal più alto.

# Codice
```swift
func podio(_ punteggi: [Int]) -> [Int] {
    // scrivi qui
    return punteggi
}
```

# Test
```swift
let p = [40, 90, 10, 70, 85]
eq("podio", podio(p), [90, 85, 70])
eq("originale", p, [40, 90, 10, 70, 85])
```

# Suggerimenti
1. `sorted(by: >)`
2. Poi `Array(... .prefix(3))`.

# Soluzione
```swift
func podio(_ punteggi: [Int]) -> [Int] {
    return Array(punteggi.sorted(by: >).prefix(3))
}
```
