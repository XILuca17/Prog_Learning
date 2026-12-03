---
title: "Testo: interpolazione"
type: code
xp: 25
---

# Spiegazione
Dentro una stringa, `\(...)` inserisce un valore. Le stringhe si uniscono con `+`:

```swift
let nome = "Ada"
let lv = 7
"\(nome) lv\(lv)"        // "Ada lv7"
"\(nome.count) lettere"   // count è il numero di caratteri
```

# Esempio
```swift
let nome = "Luna"
print("\(nome) ha \(nome.count) lettere")
```

# Esercizio
Completa `scheda(_ nome: String, _ livello: Int, _ oro: Int)` → ad esempio `"Luna lv4 - 12 oro"`.

# Codice
```swift
func scheda(_ nome: String, _ livello: Int, _ oro: Int) -> String {
    // scrivi qui
    return ""
}
```

# Test
```swift
eq("Luna", scheda("Luna", 4, 12), "Luna lv4 - 12 oro")
eq("Bob", scheda("Bob", 10, 0), "Bob lv10 - 0 oro")
```

# Suggerimenti
1. `"\(nome) lv\(livello) - \(oro) oro"`
2. Attenzione agli spazi.

# Soluzione
```swift
func scheda(_ nome: String, _ livello: Int, _ oro: Int) -> String {
    return "\(nome) lv\(livello) - \(oro) oro"
}
```
