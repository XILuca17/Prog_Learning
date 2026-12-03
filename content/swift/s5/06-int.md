---
title: "Da testo a numero"
type: code
xp: 25
---

# Spiegazione
`Int("42")` prova a convertire: restituisce un **opzionale**, cioè `42` oppure `nil` se il testo non è un numero. Con `??` si dà un valore di riserva:

```swift
Int("42")          // Optional(42)
Int("ciao")        // nil
Int("ciao") ?? 0   // 0
String(7)          // "7"
```

# Esempio
```swift
let n = Int("12") ?? 0
print(n * 2)
```

# Esercizio
Completa `sommaTesti(_ testi: [String])`: la somma dei testi che sono numeri validi, ignorando gli altri.

# Codice
```swift
func sommaTesti(_ testi: [String]) -> Int {
    // scrivi qui
    return -1
}
```

# Test
```swift
eq("misti", sommaTesti(["3", "ciao", "4", ""]), 7)
eq("negativi", sommaTesti(["-2", "5"]), 3)
```

# Suggerimenti
1. `Int(x) ?? 0`
2. Somma in un ciclo.

# Soluzione
```swift
func sommaTesti(_ testi: [String]) -> Int {
    var t = 0
    for x in testi {
        t += Int(x) ?? 0
    }
    return t
}
```
