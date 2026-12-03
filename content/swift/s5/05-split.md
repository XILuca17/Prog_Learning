---
title: "Spezzare e unire"
type: code
xp: 25
---

# Spiegazione
- `s.split(separator: " ")` spezza e **salta** i pezzi vuoti (spazi doppi)
- `parti.joined(separator: "-")` unisce

```swift
let p = "a,b,c".split(separator: ",")
p.joined(separator: " / ")   // "a / b / c"
```

# Esempio
```swift
let p = "rosso verde blu".split(separator: " ")
print(p.count, p.joined(separator: "+"))
```

# Esercizio
Completa `slug(_ titolo: String)`: minuscolo e parole unite da trattini (`"  Il Drago  Rosso "` → `"il-drago-rosso"`).

# Codice
```swift
func slug(_ titolo: String) -> String {
    // scrivi qui
    return ""
}
```

# Test
```swift
eq("titolo", slug("  Il Drago  Rosso "), "il-drago-rosso")
eq("una parola", slug("Pixel"), "pixel")
```

# Suggerimenti
1. `lowercased()` e poi `split(separator: " ")`.
2. `joined(separator: "-")`

# Soluzione
```swift
func slug(_ titolo: String) -> String {
    return titolo.lowercased().split(separator: " ").joined(separator: "-")
}
```
