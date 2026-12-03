---
title: "Valori predefiniti"
type: code
xp: 25
---

# Spiegazione
Un parametro può avere un **valore predefinito**: chi chiama può ometterlo.

```swift
func saluta(_ nome: String, saluto: String = "Ciao") -> String {
    return "\(saluto), \(nome)!"
}
saluta("Ada")                    // "Ciao, Ada!"
saluta("Ada", saluto: "Salve")   // "Salve, Ada!"
```

# Esempio
```swift
func potenza(_ b: Int, esponente e: Int = 2) -> Int {
    var r = 1
    for _ in 0..<e { r *= b }
    return r
}
```

# Esercizio
Scrivi `barra(_ pieni: Int, totale: Int = 10, simbolo: String = "#") -> String`: `pieni` simboli seguiti da trattini fino a `totale`.

# Codice
```swift
// scrivi qui le funzioni
```

# Test
```swift
eq("predefiniti", barra(3), "###-------")
eq("totale", barra(3, totale: 5), "###--")
eq("simbolo", barra(2, totale: 4, simbolo: "*"), "**--")
```

# Suggerimenti
1. `String(repeating: simbolo, count: pieni)`
2. I predefiniti: `totale: Int = 10`.

# Soluzione
```swift
func barra(_ pieni: Int, totale: Int = 10, simbolo: String = "#") -> String {
    return String(repeating: simbolo, count: pieni) + String(repeating: "-", count: totale - pieni)
}
```
