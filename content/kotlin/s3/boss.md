---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

# Esempio
```kotlin
fun main() {
    // scrivi qui
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```kotlin
// scrivi qui le funzioni
```

# Fase 1
Scrivi `fattoriale(n: Int): Long`.

# Test 1
```kotlin
eq("5!", fattoriale(5), 120L)
eq("0!", fattoriale(0), 1L)
eq("15!", fattoriale(15), 1307674368000L)
```

# Suggerimenti 1
1. Accumulatore `var r = 1L`.
2. `for (i in 2..n)`

# Fase 2
Aggiungi `scale(piani: Int): Int`: quante scale se ognuna sale 3 piani (con `while`).

# Test 2
```kotlin
eq("10 piani", scale(10), 4)
eq("9 piani", scale(9), 3)
eq("0", scale(0), 0)
```

# Suggerimenti 2
1. Due contatori.
2. `while (saliti < piani)`

# Fase 3
Aggiungi `primo(n: Int): Boolean`.

# Test 3
```kotlin
eq("2", primo(2), true)
eq("97", primo(97), true)
eq("91", primo(91), false)
eq("1", primo(1), false)
```

# Suggerimenti 3
1. Minori di 2: falso.
2. Prova i divisori finché `d * d <= n`.

# Suggerimenti
1. Accumulatore `var r = 1L`.
2. `for (i in 2..n)`

# Soluzione
```kotlin
fun fattoriale(n: Int): Long {
    var r = 1L
    for (i in 2..n) r *= i
    return r
}

fun scale(piani: Int): Int {
    var saliti = 0
    var n = 0
    while (saliti < piani) {
        saliti += 3
        n++
    }
    return n
}

fun primo(n: Int): Boolean {
    if (n < 2) return false
    var d = 2
    while (d * d <= n) {
        if (n % d == 0) return false
        d++
    }
    return true
}
```
