---
title: "let e var"
type: code
xp: 25
---

# Spiegazione
- `let` crea una **costante**: non può cambiare (preferiscila sempre)
- `var` crea una variabile che può cambiare

Swift deduce il tipo da solo, ma puoi anche scriverlo:

```swift
let nome = "Ada"
var vite: Int = 3
vite -= 1
```

# Esempio
```swift
var oro = 50
oro += 10
print("Oro: \(oro)")
```

# Esercizio
Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.

# Codice
```swift
// scrivi qui
```

# Output atteso
```
Monete: 70
```

# Suggerimenti
1. Serve `var`, perché cambia.
2. `monete += 15` e `monete *= 2`.

# Soluzione
```swift
var monete = 20
monete += 15
monete *= 2
print("Monete: \(monete)")
```
