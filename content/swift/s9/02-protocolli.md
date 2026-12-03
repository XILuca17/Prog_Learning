---
title: "Protocolli"
type: code
xp: 25
---

# Spiegazione
Un **protocollo** elenca ciò che un tipo promette di avere. Lo possono adottare struct, classi ed enum, e un tipo può adottarne più di uno:

```swift
protocol Forma {
    func area() -> Double
}
struct Quadrato: Forma {
    let lato: Double
    func area() -> Double { lato * lato }
}
let forme: [Forma] = [Quadrato(lato: 2)]
```

# Esempio
```swift
protocol Saluto {
    func ciao() -> String
}
struct Gatto: Saluto {
    func ciao() -> String { "miao" }
}
```

# Esercizio
Crea il protocollo `Forma` con `area() -> Double`, le struct `Cerchio(r)` (area `3.14 * r * r`) e `Rett(b, h)`, e la funzione `areaTotale(_ forme: [Forma]) -> Double`.

# Codice
```swift
// scrivi qui il protocollo, le struct e areaTotale
```

# Test
```swift
eq("cerchio", Cerchio(r: 10).area(), 314.0)
eq("totale", areaTotale([Cerchio(r: 10), Rett(b: 2, h: 3)]), 320.0)
eq("vuoto", areaTotale([]), 0.0)
```

# Suggerimenti
1. `protocol Forma { func area() -> Double }`
2. `struct Cerchio: Forma { ... }`

# Soluzione
```swift
protocol Forma {
    func area() -> Double
}

struct Cerchio: Forma {
    let r: Double
    func area() -> Double { 3.14 * r * r }
}

struct Rett: Forma {
    let b: Double
    let h: Double
    func area() -> Double { b * h }
}

func areaTotale(_ forme: [Forma]) -> Double {
    var t = 0.0
    for f in forme {
        t += f.area()
    }
    return t
}
```
