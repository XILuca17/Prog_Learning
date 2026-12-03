---
title: "Estendere i tipi: extension"
type: code
xp: 25
---

# Spiegazione
Con `extension` puoi **aggiungere** metodi e proprietà a tipi che esistono già, anche `Int` o `String`:

```swift
extension Int {
    var pari: Bool { self % 2 == 0 }
    func volte(_ s: String) -> String { String(repeating: s, count: self) }
}
4.pari          // true
3.volte("ab")   // "ababab"
```

# Esempio
```swift
extension String {
    func urla() -> String { uppercased() + "!" }
}
print("ciao".urla())
```

# Esercizio
Aggiungi a `String` la proprietà calcolata `vocali: Int` (quante a, e, i, o, u, ignorando le maiuscole) e a `Int` il metodo `cifre() -> [Int]` (`2024.cifre()` → `[2, 0, 2, 4]`).

# Codice
```swift
// scrivi qui le estensioni
```

# Test
```swift
eq("vocali", "PixelCode".vocali, 4)
eq("nessuna", "xyz".vocali, 0)
eq("cifre", 2024.cifre(), [2, 0, 2, 4])
```

# Suggerimenti
1. `extension String { var vocali: Int { ... } }`
2. Dentro, `self` è il valore stesso.

# Soluzione
```swift
extension String {
    var vocali: Int {
        var n = 0
        for c in lowercased() where "aeiou".contains(c) {
            n += 1
        }
        return n
    }
}

extension Int {
    func cifre() -> [Int] {
        var r: [Int] = []
        for c in String(self) {
            r.append(c.wholeNumberValue!)
        }
        return r
    }
}
```
