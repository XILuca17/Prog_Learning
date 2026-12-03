---
title: "Scorrere una lista"
type: code
xp: 25
---

# Spiegazione
```kotlin
for (v in voti) println(v)
for (i in voti.indices) println("$i: ${voti[i]}")
for ((i, v) in voti.withIndex()) println("$i: $v")
```

# Esempio
```kotlin
val zaino = listOf("spada", "mappa")
for ((i, o) in zaino.withIndex()) println("${i + 1}. $o")
```

# Esercizio
Completa `posizioniPari(v: List<Int>)`: la somma degli elementi nelle posizioni pari (0, 2, 4…), usando `withIndex()`.

# Codice
```kotlin
fun posizioniPari(v: List<Int>): Int {
    // scrivi qui
    return -1
}
```

# Test
```kotlin
eq("cinque", posizioniPari(listOf(10, 1, 20, 2, 30)), 60)
eq("vuota", posizioniPari(listOf()), 0)
```

# Suggerimenti
1. `for ((i, x) in v.withIndex())`
2. Somma solo se `i % 2 == 0`.

# Soluzione
```kotlin
fun posizioniPari(v: List<Int>): Int {
    var s = 0
    for ((i, x) in v.withIndex()) {
        if (i % 2 == 0) s += x
    }
    return s
}
```
