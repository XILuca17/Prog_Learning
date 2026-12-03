---
title: "filter e map"
type: code
xp: 25
---

# Spiegazione
Le liste hanno funzioni che prendono una lambda:

```kotlin
numeri.filter { it % 2 == 0 }    // tiene i pari
numeri.map { it * it }           // li trasforma
numeri.sumOf { it * 2 }
parole.any { it.length > 5 }     // ce n'è almeno una?
parole.all { it.isNotEmpty() }   // lo sono tutte?
```

# Esempio
```kotlin
val v = listOf(1, 2, 3, 4)
println(v.filter { it > 2 }.map { it * 10 })
```

# Esercizio
Completa `lunghezzeLunghe(parole: List<String>)` (le lunghezze delle parole con più di 3 lettere) e `sommaQuadrati(v: List<Int>)`, senza cicli.

# Codice
```kotlin
fun lunghezzeLunghe(parole: List<String>): List<Int> {
    // scrivi qui
    return listOf()
}

fun sommaQuadrati(v: List<Int>): Int {
    // scrivi qui
    return -1
}
```

# Test
```kotlin
eq("lunghe", lunghezzeLunghe(listOf("re", "drago", "elfo", "su")), listOf(5, 4))
eq("quadrati", sommaQuadrati(listOf(1, 2, 3)), 14)
eq("vuota", sommaQuadrati(listOf()), 0)
```

# Suggerimenti
1. `.filter { ... }.map { it.length }`
2. `v.sumOf { it * it }`

# Soluzione
```kotlin
fun lunghezzeLunghe(parole: List<String>): List<Int> {
    return parole.filter { it.length > 3 }.map { it.length }
}

fun sommaQuadrati(v: List<Int>): Int {
    return v.sumOf { it * it }
}
```
