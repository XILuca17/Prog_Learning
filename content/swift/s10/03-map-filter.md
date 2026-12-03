---
title: "map e filter"
type: code
xp: 25
---

# Spiegazione
Gli array hanno metodi che prendono una closure:

```swift
numeri.filter { $0 % 2 == 0 }    // tiene i pari
numeri.map { $0 * $0 }           // li trasforma
parole.contains { $0.count > 5 } // ce n'è almeno una?
numeri.compactMap { Int($0) }    // trasforma e scarta i nil
```

# Esempio
```swift
let v = [1, 2, 3, 4]
print(v.filter { $0 > 2 }.map { $0 * 10 })
```

# Esercizio
Completa `lunghezzeLunghe(_ parole: [String])` (le lunghezze delle parole con più di 3 lettere) e `numeriValidi(_ testi: [String])` (i testi convertibili in `Int`, con `compactMap`), senza cicli.

# Codice
```swift
func lunghezzeLunghe(_ parole: [String]) -> [Int] {
    // scrivi qui
    return []
}

func numeriValidi(_ testi: [String]) -> [Int] {
    // scrivi qui
    return []
}
```

# Test
```swift
eq("lunghe", lunghezzeLunghe(["re", "drago", "elfo", "su"]), [5, 4])
eq("validi", numeriValidi(["3", "x", "-1", ""]), [3, -1])
```

# Suggerimenti
1. `.filter { ... }.map { $0.count }`
2. `testi.compactMap { Int($0) }`

# Soluzione
```swift
func lunghezzeLunghe(_ parole: [String]) -> [Int] {
    return parole.filter { $0.count > 3 }.map { $0.count }
}

func numeriValidi(_ testi: [String]) -> [Int] {
    return testi.compactMap { Int($0) }
}
```
