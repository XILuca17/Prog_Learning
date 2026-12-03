---
title: "Uscire presto: guard"
type: code
xp: 25
---

# Spiegazione
`guard` controlla una condizione e, se è **falsa**, esce subito (con `return` o `throw`). Con `guard let` si apre un opzionale e il valore resta disponibile **dopo**:

```swift
func iniziale(_ s: String) -> String {
    guard let c = s.first else {
        return "?"
    }
    return String(c)
}
```

# Esempio
```swift
func dimezza(_ n: Int) -> Int? {
    guard n % 2 == 0 else { return nil }
    return n / 2
}
print(dimezza(8) ?? -1, dimezza(7) ?? -1)
```

# Esercizio
Scrivi `etaValida(_ testo: String) -> Int?` usando `guard`: converte il testo in `Int` e restituisce `nil` se non è un numero o se non è tra 0 e 130.

# Codice
```swift
func etaValida(_ testo: String) -> Int? {
    // scrivi qui
    return Int(testo)
}
```

# Test
```swift
eq("valida", etaValida("42"), 42)
eq("testo", etaValida("ciao"), nil)
eq("negativa", etaValida("-3"), nil)
eq("troppo", etaValida("200"), nil)
```

# Suggerimenti
1. `guard let n = Int(testo) else { return nil }`
2. Un secondo `guard` per l'intervallo.

# Soluzione
```swift
func etaValida(_ testo: String) -> Int? {
    guard let n = Int(testo) else {
        return nil
    }
    guard n >= 0 && n <= 130 else {
        return nil
    }
    return n
}
```
