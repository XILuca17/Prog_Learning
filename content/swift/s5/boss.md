---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene.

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
Scrivi `acronimo(_ frase: String) -> String`: le iniziali maiuscole.

# Test 1
```swift
eq("PNG", acronimo("portable network graphics"), "PNG")
eq("spazi", acronimo("  ciao  mondo "), "CM")
```

# Suggerimenti 1
1. `frase.split(separator: " ")`
2. Per ogni parola, `p.prefix(1).uppercased()`.

# Fase 2
Aggiungi `palindroma(_ s: String) -> Bool` (ignora spazi e maiuscole).

# Test 2
```swift
eq("Anna", palindroma("Anna"), true)
eq("frase", palindroma("I topi non avevano nipoti"), true)
eq("no", palindroma("pixel"), false)
```

# Suggerimenti 2
1. Togli gli spazi: `s.lowercased().split(separator: " ").joined()`.
2. Confrontala con `String(p.reversed())`.

# Fase 3
Aggiungi `contaVocali(_ s: String) -> Int` (a, e, i, o, u, ignorando le maiuscole).

# Test 3
```swift
eq("vocali", contaVocali("PixelCode"), 4)
eq("nessuna", contaVocali("xyz"), 0)
```

# Suggerimenti 3
1. `for c in s.lowercased()`
2. `if "aeiou".contains(c)`

# Suggerimenti
1. `frase.split(separator: " ")`
2. Per ogni parola, `p.prefix(1).uppercased()`.

# Soluzione
```swift
func acronimo(_ frase: String) -> String {
    var r = ""
    for p in frase.split(separator: " ") {
        r += p.prefix(1).uppercased()
    }
    return r
}

func palindroma(_ s: String) -> Bool {
    let p = s.lowercased().split(separator: " ").joined()
    return p == String(p.reversed())
}

func contaVocali(_ s: String) -> Int {
    var n = 0
    for c in s.lowercased() {
        if "aeiou".contains(c) {
            n += 1
        }
    }
    return n
}
```
