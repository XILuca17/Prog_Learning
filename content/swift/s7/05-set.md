---
title: "Insiemi: Set"
type: code
xp: 25
---

# Spiegazione
Un `Set` non ha doppioni e non ha ordine:

```swift
var visti: Set<String> = []
visti.insert("a")
visti.contains("a")      // true
Set([1, 2]).intersection([2, 3])   // [2]
Set([1, 2, 3]).subtracting([2])    // [1, 3]
```

# Esempio
```swift
let l = Set("mamma")
print(l.count)
```

# Esercizio
Completa `primoRipetuto(_ v: [String]) -> String?`: il primo elemento che compare per la seconda volta, oppure `nil`.

# Codice
```swift
func primoRipetuto(_ v: [String]) -> String? {
    // scrivi qui
    return ""
}
```

# Test
```swift
eq("ripetuto", primoRipetuto(["a", "b", "c", "b", "a"]), "b")
eq("nessuno", primoRipetuto(["x", "y"]), nil)
```

# Suggerimenti
1. Se `visti.contains(x)`, l'hai trovato.
2. `String?` vuol dire che può essere `nil`.

# Soluzione
```swift
func primoRipetuto(_ v: [String]) -> String? {
    var visti: Set<String> = []
    for x in v {
        if visti.contains(x) {
            return x
        }
        visti.insert(x)
    }
    return nil
}
```
