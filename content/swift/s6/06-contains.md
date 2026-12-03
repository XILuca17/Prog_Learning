---
title: "Cercare: contains e firstIndex"
type: code
xp: 25
---

# Spiegazione
```swift
zaino.contains("spada")          // true se c'è
zaino.firstIndex(of: "mappa")    // la posizione, oppure nil
voti.max()                       // opzionale
```

# Esempio
```swift
let v = [3, 9, 2, 9]
print(v.contains(9), v.firstIndex(of: 9) ?? -1, v.max() ?? 0)
```

# Esercizio
Completa `ordinateUniche(_ parole: [String])`: senza doppioni (con `contains`), in ordine alfabetico.

# Codice
```swift
func ordinateUniche(_ parole: [String]) -> [String] {
    // scrivi qui
    return parole
}
```

# Test
```swift
eq("uniche", ordinateUniche(["mappa", "corda", "mappa", "arco"]), ["arco", "corda", "mappa"])
```

# Suggerimenti
1. Aggiungi solo se `!r.contains(p)`.
2. Alla fine `r.sorted()`.

# Soluzione
```swift
func ordinateUniche(_ parole: [String]) -> [String] {
    var r: [String] = []
    for p in parole {
        if !r.contains(p) {
            r.append(p)
        }
    }
    return r.sorted()
}
```
