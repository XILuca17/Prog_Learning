---
title: "Più casi: else if"
type: code
xp: 25
---

# Spiegazione
```swift
if voto >= 9 {
    return "ottimo"
} else if voto >= 6 {
    return "sufficiente"
}
return "insufficiente"
```

# Esempio
```swift
let t = 18
if t > 25 {
    print("caldo")
} else if t > 15 {
    print("mite")
} else {
    print("freddo")
}
```

# Esercizio
Completa `rango(_ punti: Int)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```swift
func rango(_ punti: Int) -> String {
    // scrivi qui
    return ""
}
```

# Test
```swift
eq("95", rango(95), "oro")
eq("70", rango(70), "argento")
eq("55", rango(55), "bronzo")
eq("10", rango(10), "nessuno")
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. L'ultimo `return` copre il resto.

# Soluzione
```swift
func rango(_ punti: Int) -> String {
    if punti >= 90 {
        return "oro"
    } else if punti >= 70 {
        return "argento"
    } else if punti >= 50 {
        return "bronzo"
    }
    return "nessuno"
}
```
