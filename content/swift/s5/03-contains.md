---
title: "Cercare e sostituire"
type: code
xp: 25
---

# Spiegazione
```swift
import Foundation

"banana".contains("nan")                            // true
"banana".hasPrefix("ba")                            // true
"banana".hasSuffix("na")                            // true
"banana".replacingOccurrences(of: "a", with: "o")   // "bonono"
```

# Esempio
```swift
import Foundation

let f = "il drago rosso"
print(f.contains("drago"), f.hasPrefix("il"))
```

# Esercizio
Completa `censura(_ frase: String, _ parola: String)`: ogni occorrenza di `parola` diventa tanti `*`.

# Codice
```swift
import Foundation

func censura(_ frase: String, _ parola: String) -> String {
    // scrivi qui
    return frase
}
```

# Test
```swift
eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***")
eq("niente", censura("tutto ok", "bug"), "tutto ok")
```

# Suggerimenti
1. `String(repeating: "*", count: parola.count)`
2. `replacingOccurrences(of:with:)`

# Soluzione
```swift
import Foundation

func censura(_ frase: String, _ parola: String) -> String {
    return frase.replacingOccurrences(of: parola, with: String(repeating: "*", count: parola.count))
}
```
