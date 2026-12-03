---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le regole.

# Esempio
```swift
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```swift
// scrivi qui le funzioni
```

# Fase 1
Scrivi `pedaggio(_ eta: Int) -> Int` con uno `switch` e gli intervalli: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.

# Test 1
```swift
eq("bambino", pedaggio(6), 0)
eq("adulto", pedaggio(30), 5)
eq("10 anni", pedaggio(10), 5)
eq("anziano", pedaggio(70), 2)
```

# Suggerimenti 1
1. `case 0..<10: return 0`
2. `case 65...: return 2`

# Fase 2
Aggiungi `puoPassare(_ eta: Int, _ monete: Int) -> Bool`.

# Test 2
```swift
eq("bastano", puoPassare(30, 5), true)
eq("non bastano", puoPassare(30, 4), false)
```

# Suggerimenti 2
1. `monete >= pedaggio(eta)`
2. Riusa `pedaggio`.

# Fase 3
Aggiungi `messaggio(_ eta: Int, _ monete: Int) -> String`: `"Passa pure"` oppure `"Ti mancano N monete"`.

# Test 3
```swift
eq("passa", messaggio(30, 9), "Passa pure")
eq("mancano", messaggio(30, 2), "Ti mancano 3 monete")
```

# Suggerimenti 3
1. Un ternario con `puoPassare`.
2. `"Ti mancano \(pedaggio(eta) - monete) monete"`

# Suggerimenti
1. `case 0..<10: return 0`
2. `case 65...: return 2`

# Soluzione
```swift
func pedaggio(_ eta: Int) -> Int {
    switch eta {
    case ..<10:
        return 0
    case 65...:
        return 2
    default:
        return 5
    }
}

func puoPassare(_ eta: Int, _ monete: Int) -> Bool {
    return monete >= pedaggio(eta)
}

func messaggio(_ eta: Int, _ monete: Int) -> String {
    return puoPassare(eta, monete) ? "Passa pure" : "Ti mancano \(pedaggio(eta) - monete) monete"
}
```
