---
title: "Passi e conto alla rovescia"
type: code
xp: 25
---

# Spiegazione
```kotlin
for (i in 0 until 10)       // da 0 a 9 (10 escluso)
for (i in 0..10 step 2)     // 0, 2, 4, ... 10
for (i in 5 downTo 1)       // 5, 4, 3, 2, 1
```

Un **accumulatore** raccoglie il risultato giro dopo giro.

# Esempio
```kotlin
var somma = 0
for (i in 1..10) somma += i
println(somma)
```

# Esercizio
Completa `sommaPari(n: Int)`: la somma dei pari da 2 a n, usando `step`.

# Codice
```kotlin
fun sommaPari(n: Int): Int {
    // scrivi qui
    return -1
}
```

# Test
```kotlin
eq("fino a 10", sommaPari(10), 30)
eq("fino a 7", sommaPari(7), 12)
eq("fino a 1", sommaPari(1), 0)
```

# Suggerimenti
1. `for (i in 2..n step 2)`
2. Parti da `var totale = 0`.

# Soluzione
```kotlin
fun sommaPari(n: Int): Int {
    var totale = 0
    for (i in 2..n step 2) totale += i
    return totale
}
```
