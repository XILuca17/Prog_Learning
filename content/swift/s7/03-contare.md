---
title: "Contare con un dizionario"
type: code
xp: 25
---

# Spiegazione
Con `default:` contare è facile:

```swift
var c: [String: Int] = [:]
for p in parole {
    c[p, default: 0] += 1
}
```

# Esempio
```swift
var c: [Character: Int] = [:]
for l in "mamma" {
    c[l, default: 0] += 1
}
print(c["m"] ?? 0)
```

# Esercizio
Completa `contaParole(_ frase: String)`: parola (minuscola) → quante volte compare.

# Codice
```swift
func contaParole(_ frase: String) -> [String: Int] {
    // scrivi qui
    return [:]
}
```

# Test
```swift
eq("conteggi", contaParole("Il gatto e il topo"), ["il": 2, "gatto": 1, "e": 1, "topo": 1])
```

# Suggerimenti
1. Le parole di `split` vanno convertite con `String(p)`.
2. `c[String(p), default: 0] += 1`

# Soluzione
```swift
func contaParole(_ frase: String) -> [String: Int] {
    var c: [String: Int] = [:]
    for p in frase.lowercased().split(separator: " ") {
        c[String(p), default: 0] += 1
    }
    return c
}
```
