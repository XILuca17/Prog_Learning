---
title: "Almeno una volta: do-while"
type: code
xp: 25
---

# Spiegazione
`do { ... } while (condizione)` esegue il blocco **almeno una volta**:

```kotlin
var n = 0
do {
    n++
} while (n < 3)
```

# Esempio
```kotlin
val x = 10
do {
    println("eseguito")
} while (x < 5)
```

# Esercizio
Completa `sommaCifre(numero: Int)` con un `do-while` (per 0 dà 0).

# Codice
```kotlin
fun sommaCifre(numero: Int): Int {
    // scrivi qui
    return -1
}
```

# Test
```kotlin
eq("2024", sommaCifre(2024), 8)
eq("999", sommaCifre(999), 27)
eq("0", sommaCifre(0), 0)
```

# Suggerimenti
1. Copia il parametro in un `var n`.
2. `s += n % 10` poi `n /= 10`.

# Soluzione
```kotlin
fun sommaCifre(numero: Int): Int {
    var n = numero
    var s = 0
    do {
        s += n % 10
        n /= 10
    } while (n > 0)
    return s
}
```
