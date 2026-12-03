---
title: "break e continue"
type: code
xp: 25
---

# Spiegazione
- `break` esce dal ciclo
- `continue` salta al giro dopo

# Esempio
```swift
for i in 1...10 {
    if i % 2 == 0 { continue }
    if i > 7 { break }
    print(i)
}
```

# Esercizio
Completa `primoDivisore(_ n: Int)`: il più piccolo divisore di n maggiore di 1 (per un primo è n). Usa `break`.

# Codice
```swift
func primoDivisore(_ n: Int) -> Int {
    // scrivi qui
    return 0
}
```

# Test
```swift
eq("91", primoDivisore(91), 7)
eq("primo", primoDivisore(13), 13)
eq("pari", primoDivisore(100), 2)
```

# Suggerimenti
1. Un `var d = 2` e un ciclo `while d < n`.
2. Appena `n % d == 0`, `break`.

# Soluzione
```swift
func primoDivisore(_ n: Int) -> Int {
    var d = 2
    while d < n {
        if n % d == 0 {
            break
        }
        d += 1
    }
    return d
}
```
