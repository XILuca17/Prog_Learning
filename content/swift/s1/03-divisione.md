---
title: "Divisione e conversioni"
type: code
xp: 25
---

# Spiegazione
Tra due `Int`, `/` è una divisione **intera** e `%` dà il resto. Swift **non** mescola i tipi da solo: per i decimali converti con `Double(...)`.

Per farlo controllare dal gioco, scriverai delle **funzioni**:

```swift
func media(_ a: Int, _ b: Int) -> Double {
    return Double(a + b) / 2
}
```

Il `_` permette di chiamarla senza scrivere i nomi: `media(3, 4)`.

# Esempio
```swift
print(17 / 5)          // 3
print(17 % 5)          // 2
print(Double(17) / 5)  // 3.4
```

# Esercizio
Completa `minutiAvanzati(_ totale: Int)` (i minuti che restano tolte le ore piene) e `media(_ a: Int, _ b: Int)` (con la virgola).

# Codice
```swift
func minutiAvanzati(_ totale: Int) -> Int {
    // scrivi qui
    return -1
}

func media(_ a: Int, _ b: Int) -> Double {
    // scrivi qui
    return 0
}
```

# Test
```swift
eq("135 minuti", minutiAvanzati(135), 15)
eq("60 minuti", minutiAvanzati(60), 0)
eq("media 3 e 4", media(3, 4), 3.5)
```

# Suggerimenti
1. `totale % 60`
2. `Double(a + b) / 2`

# Soluzione
```swift
func minutiAvanzati(_ totale: Int) -> Int {
    return totale % 60
}

func media(_ a: Int, _ b: Int) -> Double {
    return Double(a + b) / 2
}
```
