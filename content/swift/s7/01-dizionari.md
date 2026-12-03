---
title: "Dizionari"
type: code
xp: 25
---

# Spiegazione
Un dizionario associa chiavi e valori:

```swift
var prezzi = ["spada": 50, "arco": 30]
prezzi["scudo"] = 40      // aggiunge
prezzi["arco"] = nil      // toglie
prezzi.count
```

# Esempio
```swift
let capitali = ["Italia": "Roma"]
print(capitali["Italia"] ?? "?")
```

# Esercizio
Completa `drago()`: crea un dizionario con `"vita"` → 100 e `"forza"` → 12, porta la vita a 70, aggiungi `"livello"` → 5 e restituiscilo.

# Codice
```swift
func drago() -> [String: Int] {
    // scrivi qui
    return [:]
}
```

# Test
```swift
eq("drago", drago(), ["vita": 70, "forza": 12, "livello": 5])
```

# Suggerimenti
1. `var d = ["vita": 100, "forza": 12]`
2. `d["livello"] = 5`

# Soluzione
```swift
func drago() -> [String: Int] {
    var d = ["vita": 100, "forza": 12]
    d["vita"] = 70
    d["livello"] = 5
    return d
}
```
