---
title: "Lettere e lunghezza"
type: code
xp: 25
---

# Spiegazione
In Swift le stringhe non si leggono con un numero tra `[ ]`: si usano metodi come `prefix`, `suffix`, `first`, `last`:

```swift
let s = "pixel"
s.count          // 5
s.first          // "p" (opzionale: la stringa potrebbe essere vuota)
s.prefix(2)      // "pi"
s.suffix(2)      // "el"
String(s.reversed())   // "lexip"
```

# Esempio
```swift
let n = "Leonardo"
print(n.count, n.prefix(3))
```

# Esercizio
Completa `codice(_ nome: String)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).

# Codice
```swift
func codice(_ nome: String) -> String {
    // scrivi qui
    return ""
}
```

# Test
```swift
eq("Leonardo", codice("Leonardo"), "Leodo")
eq("Pixel", codice("Pixel"), "Pixel")
```

# Suggerimenti
1. `nome.prefix(3)` e `nome.suffix(2)`.
2. Convertili con `String(...)` prima di unirli.

# Soluzione
```swift
func codice(_ nome: String) -> String {
    return String(nome.prefix(3)) + String(nome.suffix(2))
}
```
