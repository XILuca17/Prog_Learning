---
title: "Valori che mancano: ?? e default"
type: code
xp: 25
---

# Spiegazione
`dizionario[chiave]` restituisce un **opzionale**: il valore, oppure `nil` se la chiave non c'è. Due modi per avere un valore sicuro:

```swift
prezzi["scudo"] ?? 0               // 0 se manca
prezzi["scudo", default: 0]        // uguale
```

# Esempio
```swift
let p = ["mela": 1]
print(p["pera"] ?? -1)
```

# Esercizio
Completa `prezzo(_ listino: [String: Int], _ oggetto: String)`: il prezzo oppure -1.

# Codice
```swift
func prezzo(_ listino: [String: Int], _ oggetto: String) -> Int {
    // scrivi qui
    return 0
}
```

# Test
```swift
let l = ["spada": 50, "sasso": 0]
eq("presente", prezzo(l, "spada"), 50)
eq("gratis", prezzo(l, "sasso"), 0)
eq("assente", prezzo(l, "arco"), -1)
```

# Suggerimenti
1. `listino[oggetto] ?? -1`
2. Una sola riga!

# Soluzione
```swift
func prezzo(_ listino: [String: Int], _ oggetto: String) -> Int {
    return listino[oggetto] ?? -1
}
```
