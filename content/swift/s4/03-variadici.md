---
title: "Quanti argomenti vuoi"
type: code
xp: 25
---

# Spiegazione
Con `...` dopo il tipo, una funzione accetta **quanti argomenti vuoi**; dentro, sono un array:

```swift
func somma(_ numeri: Int...) -> Int {
    var t = 0
    for n in numeri { t += n }
    return t
}
somma(1, 2, 3)   // 6
somma()          // 0
```

# Esempio
```swift
func saluta(_ nomi: String...) {
    for n in nomi { print("Ciao \(n)") }
}
```

# Esercizio
Scrivi `massimo(_ primo: Int, _ altri: Int...) -> Int` con un ciclo.

# Codice
```swift
// scrivi qui le funzioni
```

# Test
```swift
eq("tre numeri", massimo(3, 9, 2), 9)
eq("uno solo", massimo(-4), -4)
```

# Suggerimenti
1. Parti da `var m = primo`.
2. Scorri `altri` con un `for`.

# Soluzione
```swift
func massimo(_ primo: Int, _ altri: Int...) -> Int {
    var m = primo
    for n in altri {
        if n > m {
            m = n
        }
    }
    return m
}
```
