---
title: "Generics"
type: code
xp: 25
---

# Spiegazione
I **generics** rendono una funzione o un tipo valido per qualsiasi tipo `T`. Si può chiedere che `T` rispetti un protocollo, ad esempio `Comparable` (si può confrontare con `<`):

```swift
func primo<T>(_ v: [T]) -> T? { v.first }

func massimo<T: Comparable>(_ a: T, _ b: T) -> T {
    a > b ? a : b
}
massimo(3, 9)        // 9
massimo("re", "elfo")  // "re"
```

# Esempio
```swift
struct Scatola<T> {
    let contenuto: T
}
print(Scatola(contenuto: 42).contenuto)
```

# Esercizio
Crea la struct generica `Pila<T>` con `mutating func metti(_ x: T)`, `mutating func togli() -> T?` (l'ultimo messo, `nil` se vuota) e la proprietà calcolata `quanti`.

# Codice
```swift
struct Pila<T> {
    // scrivi qui
}
```

# Test
```swift
var pila = Pila<Int>()
pila.metti(1)
pila.metti(2)
pila.metti(3)
eq("quanti", pila.quanti, 3)
eq("ultimo", pila.togli(), 3)
var ps = Pila<String>()
ps.metti("a")
eq("string", ps.togli(), "a")
eq("vuota", ps.togli(), nil)
```

# Suggerimenti
1. `struct Pila<T> { private var dati: [T] = [] ... }`
2. `dati.popLast()` toglie l'ultimo o dà `nil`.

# Soluzione
```swift
struct Pila<T> {
    private var dati: [T] = []

    var quanti: Int { dati.count }

    mutating func metti(_ x: T) {
        dati.append(x)
    }

    mutating func togli() -> T? {
        return dati.popLast()
    }
}
```
