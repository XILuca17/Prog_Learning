---
title: "Descrivere un oggetto"
type: code
xp: 25
---

# Spiegazione
Per decidere come un tipo si stampa, lo si fa conformare al protocollo `CustomStringConvertible`, dando la proprietà `description`:

```swift
struct Oro: CustomStringConvertible {
    let n: Int
    var description: String { "\(n) oro" }
}
print(Oro(n: 5))    // 5 oro
```

# Esempio
```swift
struct Gemma: CustomStringConvertible {
    let colore: String
    var description: String { "gemma \(colore)" }
}
print(Gemma(colore: "rossa"))
```

# Esercizio
Crea la `struct Mostro: CustomStringConvertible` con `nome` e `livello`, la cui `description` è ad esempio `Slime (lv 3)`.

# Codice
```swift
// scrivi qui la struct Mostro
```

# Test
```swift
eq("description", Mostro(nome: "Slime", livello: 3).description, "Slime (lv 3)")
eq("interpolazione", "\(Mostro(nome: "Topo", livello: 1))", "Topo (lv 1)")
```

# Suggerimenti
1. `struct Mostro: CustomStringConvertible`
2. `var description: String { ... }`

# Soluzione
```swift
struct Mostro: CustomStringConvertible {
    let nome: String
    let livello: Int

    var description: String {
        "\(nome) (lv \(livello))"
    }
}
```
