---
title: "Metodi"
type: code
xp: 25
---

# Spiegazione
Le funzioni dentro una struct (**metodi**) usano le sue proprietà:

```swift
struct Rettangolo {
    let base: Int
    let altezza: Int
    func area() -> Int { base * altezza }
}
Rettangolo(base: 3, altezza: 4).area()   // 12
```

Se una funzione è una sola espressione, il `return` si può omettere.

# Esempio
```swift
struct Moneta {
    let valore: Int
    func doppio() -> Int { valore * 2 }
}
```

# Esercizio
Crea la `struct Rettangolo` (base, altezza) con i metodi `area()`, `perimetro()` e `quadrato()`.

# Codice
```swift
// scrivi qui la struct Rettangolo
```

# Test
```swift
let r = Rettangolo(base: 3, altezza: 4)
eq("area", r.area(), 12)
eq("perimetro", r.perimetro(), 14)
eq("non quadrato", r.quadrato(), false)
eq("quadrato", Rettangolo(base: 2, altezza: 2).quadrato(), true)
```

# Suggerimenti
1. I metodi vanno tra le `{ }` della struct.
2. Usano direttamente `base` e `altezza`.

# Soluzione
```swift
struct Rettangolo {
    let base: Int
    let altezza: Int

    func area() -> Int { base * altezza }

    func perimetro() -> Int { 2 * (base + altezza) }

    func quadrato() -> Bool { base == altezza }
}
```
