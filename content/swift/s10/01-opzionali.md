---
title: "Opzionali: if let"
type: code
xp: 25
---

# Spiegazione
Un **opzionale** (`Int?`, `String?`) contiene un valore **oppure** `nil`. Per usarlo in sicurezza lo si "apre":

```swift
let n: Int? = Int("42")
if let valore = n {
    print(valore * 2)      // qui valore è un Int normale
} else {
    print("non c'è")
}
let x = n ?? 0             // valore di riserva
let l = nome?.count        // optional chaining: nil se nome è nil
```

# Esempio
```swift
let nome: String? = nil
print(nome?.count ?? 0)
```

# Esercizio
Scrivi `lunghezza(_ s: String?) -> Int` (0 se `nil`) e `primoPari(_ v: [Int]) -> Int?` (il primo pari, `nil` se non c'è).

# Codice
```swift
func lunghezza(_ s: String?) -> Int {
    // scrivi qui
    return -1
}

func primoPari(_ v: [Int]) -> Int? {
    // scrivi qui
    return 0
}
```

# Test
```swift
eq("testo", lunghezza("pixel"), 5)
eq("nil", lunghezza(nil), 0)
eq("trovato", primoPari([3, 8, 4]), 8)
eq("nessuno", primoPari([1, 3]), nil)
```

# Suggerimenti
1. `s?.count ?? 0`
2. Restituisci `nil` alla fine.

# Soluzione
```swift
func lunghezza(_ s: String?) -> Int {
    return s?.count ?? 0
}

func primoPari(_ v: [Int]) -> Int? {
    for x in v {
        if x % 2 == 0 {
            return x
        }
    }
    return nil
}
```
