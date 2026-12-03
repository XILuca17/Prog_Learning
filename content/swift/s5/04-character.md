---
title: "Scorrere le lettere: Character"
type: code
xp: 25
---

# Spiegazione
Una stringa è una sequenza di `Character`: si scorre con `for`. Ogni carattere ha proprietà utili:

```swift
for c in "R2D2" {
    if c.isNumber { ... }
    c.isLetter
    c.wholeNumberValue    // 2 per "2" (opzionale)
}
```

# Esempio
```swift
var lettere = 0
for c in "Ciao 42" {
    if c.isLetter { lettere += 1 }
}
print(lettere)
```

# Esercizio
Completa `sommaCifre(_ s: String)`: la somma di tutte le cifre presenti nel testo (`"R2-D2"` → 4).

# Codice
```swift
func sommaCifre(_ s: String) -> Int {
    // scrivi qui
    return -1
}
```

# Test
```swift
eq("R2-D2", sommaCifre("R2-D2"), 4)
eq("data", sommaCifre("3/12"), 6)
eq("nessuna", sommaCifre("ciao"), 0)
```

# Suggerimenti
1. `for c in s`
2. `if let v = c.wholeNumberValue { t += v }`

# Soluzione
```swift
func sommaCifre(_ s: String) -> Int {
    var t = 0
    for c in s {
        if let v = c.wholeNumberValue {
            t += v
        }
    }
    return t
}
```
