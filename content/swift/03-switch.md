---
title: Funzioni e switch
type: bug
xp: 25
---

# Spiegazione
Le funzioni in Swift hanno **etichette** per i parametri. Con `_` l'etichetta si omette nella chiamata:

```swift
func saluta(_ nome: String) -> String {
    return "Ciao \(nome)"
}
saluta("Ada")
```

Lo `switch` di Swift deve coprire **tutti** i casi (spesso con `default`) e accetta intervalli:

```swift
switch voto {
case 9...10: print("ottimo")
case 6..<9: print("bene")
default: print("insufficiente")
}
```

Non serve `break`: ogni caso finisce da solo.

# Esempio
```swift
func segno(_ n: Int) -> String {
    if n > 0 { return "+" }
    if n < 0 { return "-" }
    return "0"
}
```

# Esercizio
`categoria(_ peso:)` deve restituire la categoria di un pacco: fino a 2 kg compresi `"piccolo"`, da più di 2 fino a 10 compresi `"medio"`, oltre 10 `"grande"`. Il peso è un `Int` e non è mai negativo. Correggi i bug.

# Codice
```swift
func categoria(_ peso: Int) -> String {
    switch peso {
    case 0..<2:
        return "piccolo"
    case 3...10:
        return "medio"
    default:
        return "grande"
    }
}

print(categoria(5))
```

# Test
```swift
eq("0 kg", categoria(0), "piccolo")
eq("2 kg", categoria(2), "piccolo")
eq("3 kg", categoria(3), "medio")
eq("10 kg", categoria(10), "medio")
eq("11 kg", categoria(11), "grande")
```

# Suggerimenti
1. "Fino a 2 compresi" vuol dire che il 2 è piccolo: quale intervallo include il 2?
2. `0..<2` esclude il 2, `0...2` lo include.

# Soluzione
```swift
func categoria(_ peso: Int) -> String {
    switch peso {
    case 0...2:
        return "piccolo"
    case 3...10:
        return "medio"
    default:
        return "grande"
    }
}

print(categoria(5))
```
