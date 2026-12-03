---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
```kotlin
var n = 1
while (n < 100) n *= 2
```

# Esempio
```kotlin
var vite = 3
while (vite > 0) {
    println(vite)
    vite--
}
```

# Esercizio
Completa `anniPerRaddoppio(soldiIniziali: Double)`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?

# Codice
```kotlin
fun anniPerRaddoppio(soldiIniziali: Double): Int {
    // scrivi qui
    return 0
}
```

# Test
```kotlin
eq("da 100", anniPerRaddoppio(100.0), 8)
eq("da 1", anniPerRaddoppio(1.0), 8)
```

# Suggerimenti
1. I parametri sono `val`: copia in un `var soldi`.
2. `while (soldi < soldiIniziali * 2)`

# Soluzione
```kotlin
fun anniPerRaddoppio(soldiIniziali: Double): Int {
    var soldi = soldiIniziali
    var anni = 0
    while (soldi < soldiIniziali * 2) {
        soldi *= 1.1
        anni++
    }
    return anni
}
```
