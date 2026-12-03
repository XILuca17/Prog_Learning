---
title: "Costanti globali"
type: code
xp: 25
---

# Spiegazione
Le costanti fisse del programma si dichiarano con `let` fuori dalle funzioni, e le funzioni possono usarle:

```swift
let vitaMassima = 100

func cura(_ vita: Int) -> Int {
    return min(vita + 20, vitaMassima)
}
```

# Esempio
```swift
let piGreco = 3.14159
print(2 * piGreco)
```

# Esercizio
Dichiara `let secondiOra = 3600` e completa `secondi(_ ore: Int, _ minuti: Int)` usandola.

# Codice
```swift
func secondi(_ ore: Int, _ minuti: Int) -> Int {
    // scrivi qui
    return 0
}
```

# Test
```swift
eq("costante", secondiOra, 3600)
eq("1h30", secondi(1, 30), 5400)
eq("0h1", secondi(0, 1), 60)
```

# Suggerimenti
1. `let secondiOra = 3600` fuori dalla funzione.
2. Un minuto sono 60 secondi.

# Soluzione
```swift
let secondiOra = 3600

func secondi(_ ore: Int, _ minuti: Int) -> Int {
    return ore * secondiOra + minuti * 60
}
```
