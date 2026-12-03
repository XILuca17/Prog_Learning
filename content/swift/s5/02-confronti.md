---
title: "Confrontare stringhe"
type: code
xp: 25
---

# Spiegazione
`==` confronta il testo. Per ignorare le maiuscole si portano entrambe in minuscolo con `lowercased()`. Gli spazi ai lati si tolgono con `trimmingCharacters(in: .whitespaces)` (serve `import Foundation`):

```swift
import Foundation

"Ciao".lowercased() == "ciao"            // true
"  re ".trimmingCharacters(in: .whitespaces)   // "re"
```

# Esempio
```swift
let s = "drago"
print(s == "drago", s.uppercased())
```

# Esercizio
Completa `stessaParola(_ a: String, _ b: String)`: vero se sono uguali ignorando maiuscole e spazi ai lati.

# Codice
```swift
import Foundation

func stessaParola(_ a: String, _ b: String) -> Bool {
    // scrivi qui
    return a == b
}
```

# Test
```swift
eq("maiuscole", stessaParola("Drago", "DRAGO"), true)
eq("spazi", stessaParola("  elfo ", "Elfo"), true)
eq("diverse", stessaParola("orco", "orchi"), false)
```

# Suggerimenti
1. `trimmingCharacters(in: .whitespaces)`
2. Poi `lowercased()` su entrambe.

# Soluzione
```swift
import Foundation

func stessaParola(_ a: String, _ b: String) -> Bool {
    let x = a.trimmingCharacters(in: .whitespaces).lowercased()
    let y = b.trimmingCharacters(in: .whitespaces).lowercased()
    return x == y
}
```
