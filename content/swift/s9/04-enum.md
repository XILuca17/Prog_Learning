---
title: "Enum con valori associati"
type: code
xp: 25
---

# Spiegazione
Un `enum` elenca dei casi. In Swift ogni caso può **portare con sé dei valori**, che lo `switch` estrae con `let`:

```swift
enum Mossa {
    case attacco(danno: Int)
    case cura(Int)
    case fuga
}

switch m {
case .attacco(let d): ...
case .cura(let p): ...
case .fuga: ...
}
```

# Esempio
```swift
enum Direzione { case nord, est, sud, ovest }
let d = Direzione.est
if d == .est { print("verso est") }
```

# Esercizio
Dato `enum Mossa`, scrivi `applica(_ vita: Int, _ m: Mossa) -> Int`: l'attacco toglie il danno, la cura aggiunge i punti, la fuga lascia la vita com'è.

# Codice
```swift
enum Mossa {
    case attacco(danno: Int)
    case cura(Int)
    case fuga
}

// scrivi qui la funzione applica
```

# Test
```swift
eq("attacco", applica(50, .attacco(danno: 12)), 38)
eq("cura", applica(50, .cura(5)), 55)
eq("fuga", applica(50, .fuga), 50)
```

# Suggerimenti
1. `case .attacco(let d): return vita - d`
2. Lo `switch` deve coprire tutti i casi.

# Soluzione
```swift
enum Mossa {
    case attacco(danno: Int)
    case cura(Int)
    case fuga
}

func applica(_ vita: Int, _ m: Mossa) -> Int {
    switch m {
    case .attacco(let d):
        return vita - d
    case .cura(let p):
        return vita + p
    case .fuga:
        return vita
    }
}
```
