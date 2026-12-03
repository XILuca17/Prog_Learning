---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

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
Scrivi `fattoriale(_ n: Int) -> Int`.

# Test 1
```swift
eq("5!", fattoriale(5), 120)
eq("0!", fattoriale(0), 1)
eq("15!", fattoriale(15), 1307674368000)
```

# Suggerimenti 1
1. Accumulatore `var r = 1`.
2. Attento: `2...n` con n minore di 2 dà errore; usa `stride` o un `while`.

# Fase 2
Aggiungi `scale(_ piani: Int) -> Int`: quante scale se ognuna sale 3 piani (con `while`).

# Test 2
```swift
eq("10 piani", scale(10), 4)
eq("9 piani", scale(9), 3)
eq("0", scale(0), 0)
```

# Suggerimenti 2
1. Due contatori.
2. `while saliti < piani`

# Fase 3
Aggiungi `primo(_ n: Int) -> Bool`.

# Test 3
```swift
eq("2", primo(2), true)
eq("97", primo(97), true)
eq("91", primo(91), false)
eq("1", primo(1), false)
```

# Suggerimenti 3
1. Minori di 2: falso.
2. Prova i divisori finché `d * d <= n`.

# Suggerimenti
1. Accumulatore `var r = 1`.
2. Attento: `2...n` con n minore di 2 dà errore; usa `stride` o un `while`.

# Soluzione
```swift
func fattoriale(_ n: Int) -> Int {
    var r = 1
    for i in stride(from: 2, through: n, by: 1) {
        r *= i
    }
    return r
}

func scale(_ piani: Int) -> Int {
    var saliti = 0
    var n = 0
    while saliti < piani {
        saliti += 3
        n += 1
    }
    return n
}

func primo(_ n: Int) -> Bool {
    if n < 2 {
        return false
    }
    var d = 2
    while d * d <= n {
        if n % d == 0 {
            return false
        }
        d += 1
    }
    return true
}
```
