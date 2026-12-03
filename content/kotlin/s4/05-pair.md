---
title: "Due risultati: Pair"
type: code
xp: 25
---

# Spiegazione
Una funzione può restituire **due valori** con un `Pair`, creato con `to`. Chi la chiama li separa con la **destrutturazione**:

```kotlin
fun dividi(a: Int, b: Int): Pair<Int, Int> = (a / b) to (a % b)

val (q, r) = dividi(17, 5)   // q = 3, r = 2
```

# Esempio
```kotlin
val coppia = "Ada" to 9
println(coppia.first + " " + coppia.second)
```

# Esercizio
Scrivi `minMax(v: List<Int>): Pair<Int, Int>` (il minimo e il massimo) **con un ciclo**.

# Codice
```kotlin
fun minMax(v: List<Int>): Pair<Int, Int> {
    // scrivi qui
    return 0 to 0
}
```

# Test
```kotlin
val (a, b) = minMax(listOf(4, -2, 9, 3))
eq("min", a, -2)
eq("max", b, 9)
eq("uno solo", minMax(listOf(7)), 7 to 7)
```

# Suggerimenti
1. Parti dal primo elemento per entrambi.
2. `return min to max`

# Soluzione
```kotlin
fun minMax(v: List<Int>): Pair<Int, Int> {
    var min = v[0]
    var max = v[0]
    for (x in v) {
        if (x < min) min = x
        if (x > max) max = x
    }
    return min to max
}
```
