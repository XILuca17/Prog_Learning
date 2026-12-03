---
title: "Liste"
type: code
xp: 25
---

# Spiegazione
`listOf` crea una lista **di sola lettura**. Gli indici partono da 0:

```kotlin
val voti = listOf(7, 9, 6)
voti[0]          // 7
voti.size        // 3
voti.last()      // 6
voti.getOrNull(9)   // null invece di un errore
```

# Esempio
```kotlin
val n = listOf(4, 8, 15)
println(n[1] + n[2])
```

# Esercizio
Completa `ultimo(v: List<Int>)`: l'ultimo elemento, oppure -1 se la lista è vuota.

# Codice
```kotlin
fun ultimo(v: List<Int>): Int {
    // scrivi qui
    return 0
}
```

# Test
```kotlin
eq("tre", ultimo(listOf(4, 8, 15)), 15)
eq("vuota", ultimo(listOf()), -1)
```

# Suggerimenti
1. `v.isEmpty()`
2. L'ultimo è `v[v.size - 1]` (o `v.last()`).

# Soluzione
```kotlin
fun ultimo(v: List<Int>): Int {
    if (v.isEmpty()) return -1
    return v[v.size - 1]
}
```
