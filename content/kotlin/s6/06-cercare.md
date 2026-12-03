---
title: "Cercare: in, count, max"
type: code
xp: 25
---

# Spiegazione
```kotlin
"spada" in zaino          // true se c'è
voti.count { it > 5 }     // quanti sono maggiori di 5
voti.maxOrNull()          // il massimo (null se vuota)
voti.sum()
```

Le `{ ... }` sono una piccola funzione: `it` è l'elemento.

# Esempio
```kotlin
val v = listOf(3, 9, 2, 9)
println("${v.count { it == 9 }} ${v.maxOrNull()} ${v.sum()}")
```

# Esercizio
Completa `ordinateUniche(parole: List<String>)`: una lista senza doppioni, in ordine alfabetico. Poi `conta(v: List<Int>, x: Int)` con `count`.

# Codice
```kotlin
fun ordinateUniche(parole: List<String>): List<String> {
    // scrivi qui
    return parole
}

fun conta(v: List<Int>, x: Int): Int {
    // scrivi qui
    return -1
}
```

# Test
```kotlin
eq("uniche", ordinateUniche(listOf("mappa", "corda", "mappa", "arco")), listOf("arco", "corda", "mappa"))
eq("conta", conta(listOf(1, 3, 1, 1), 1), 3)
```

# Suggerimenti
1. `distinct().sorted()`
2. `v.count { it == x }`

# Soluzione
```kotlin
fun ordinateUniche(parole: List<String>): List<String> {
    return parole.distinct().sorted()
}

fun conta(v: List<Int>, x: Int): Int {
    return v.count { it == x }
}
```
