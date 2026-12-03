---
title: "Vero o falso: Bool"
type: code
xp: 25
---

# Spiegazione
I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `Bool`: `true` o `false`.

```swift
let vite = 0
let sconfitto = vite == 0   // true
```

# Esempio
```swift
print(5 > 3)
```

# Esercizio
Completa `sconfitto(_ vite: Int)`: vero se le vite sono 0 o meno.

# Codice
```swift
func sconfitto(_ vite: Int) -> Bool {
    // scrivi qui
    return false
}
```

# Test
```swift
eq("0 vite", sconfitto(0), true)
eq("3 vite", sconfitto(3), false)
eq("-1", sconfitto(-1), true)
```

# Suggerimenti
1. `return vite <= 0`
2. Il confronto è già un `Bool`.

# Soluzione
```swift
func sconfitto(_ vite: Int) -> Bool {
    return vite <= 0
}
```
