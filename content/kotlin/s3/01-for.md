---
title: "Il ciclo for"
type: code
xp: 25
---

# Spiegazione
`for` scorre un **intervallo**: `1..5` va da 1 a 5 inclusi.

```kotlin
for (i in 1..3) {
    println("giro $i")
}
```

# Esempio
```kotlin
for (i in 1..3) println(i * 10)
```

# Esercizio
Stampa i numeri da 1 a 5, uno per riga.

# Codice
```kotlin
fun main() {
    // scrivi qui
}
```

# Output atteso
```
1
2
3
4
5
```

# Suggerimenti
1. `for (i in 1..5)`
2. `println(i)`

# Soluzione
```kotlin
fun main() {
    for (i in 1..5) {
        println(i)
    }
}
```
