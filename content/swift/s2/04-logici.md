---
title: "Combinare condizioni"
type: code
xp: 25
---

# Spiegazione
`&&` (e), `||` (o), `!` (non):

```swift
if eta >= 12 && biglietto { ... }
if !piove { ... }
```

# Esempio
```swift
let pioggia = false
print(!pioggia)
```

# Esercizio
Completa `puoEntrare(_ eta: Int, _ biglietto: Bool)`: vero se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65.

# Codice
```swift
func puoEntrare(_ eta: Int, _ biglietto: Bool) -> Bool {
    // scrivi qui
    return false
}
```

# Test
```swift
eq("ragazzo con biglietto", puoEntrare(14, true), true)
eq("ragazzo senza", puoEntrare(14, false), false)
eq("bambino", puoEntrare(8, true), false)
eq("anziano", puoEntrare(70, false), true)
```

# Suggerimenti
1. Due casi uniti da `||`.
2. Restituisci direttamente l'espressione.

# Soluzione
```swift
func puoEntrare(_ eta: Int, _ biglietto: Bool) -> Bool {
    return (eta >= 12 && biglietto) || eta >= 65
}
```
