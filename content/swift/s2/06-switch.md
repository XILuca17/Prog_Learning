---
title: "Scegliere tra tanti: switch"
type: code
xp: 25
---

# Spiegazione
Lo `switch` di Swift deve coprire **tutti** i casi (`default` per il resto), non serve `break` e accetta anche intervalli:

```swift
switch voto {
case 9, 10:
    return "ottimo"
case 6..<9:
    return "buono"
default:
    return "da rifare"
}
```

# Esempio
```swift
let ora = 14
switch ora {
case 6...11:
    print("mattina")
case 12...17:
    print("pomeriggio")
default:
    print("sera")
}
```

# Esercizio
Completa `valore(_ rarita: String)` con uno `switch`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.

# Codice
```swift
func valore(_ rarita: String) -> Int {
    // scrivi qui
    return -1
}
```

# Test
```swift
eq("comune", valore("comune"), 1)
eq("raro", valore("raro"), 5)
eq("leggendario", valore("leggendario"), 20)
eq("altro", valore("boh"), 0)
```

# Suggerimenti
1. `switch rarita { case "comune": return 1 ... }`
2. Più valori nello stesso `case`, separati da virgola.

# Soluzione
```swift
func valore(_ rarita: String) -> Int {
    switch rarita {
    case "comune":
        return 1
    case "raro":
        return 5
    case "epico", "leggendario":
        return 20
    default:
        return 0
    }
}
```
