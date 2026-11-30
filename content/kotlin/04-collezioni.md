---
title: Liste e lambda
type: fill
xp: 25
---

# Spiegazione
Kotlin ha liste **immutabili** (`listOf`) e **modificabili** (`mutableListOf`), e mappe (`mapOf`, `mutableMapOf`).

Le collezioni hanno tantissime funzioni che accettano una **lambda** tra graffe, dove `it` è l'elemento corrente:

```kotlin
val numeri = listOf(1, 2, 3, 4)
numeri.filter { it % 2 == 0 }    // [2, 4]
numeri.map { it * 10 }           // [10, 20, 30, 40]
numeri.sum()                     // 10
numeri.sortedDescending()        // [4, 3, 2, 1]
```

# Esempio
```kotlin
val parole = listOf("kiwi", "mela", "banana")
println(parole.filter { it.length > 4 }.map { it.uppercase() })  // [BANANA]
```

# Esercizio
Completa `podio(punteggi)`: restituisce i **tre** punteggi più alti, dal più alto al più basso (se ce ne sono meno di tre, tutti quelli presenti).

# Codice
```kotlin
fun podio(punteggi: List<Int>): List<Int> {
    return punteggi.___().___(3)
}
```

# Test
```kotlin
eq("cinque punteggi", podio(listOf(40, 95, 12, 70, 88)), listOf(95, 88, 70))
eq("due punteggi", podio(listOf(5, 9)), listOf(9, 5))
eq("vuota", podio(listOf()), listOf<Int>())
```

# Suggerimenti
1. Prima ordina dal più grande al più piccolo: `sortedDescending()`.
2. Poi prendi i primi elementi con `take(n)`.

# Soluzione
```kotlin
fun podio(punteggi: List<Int>): List<Int> {
    return punteggi.sortedDescending().take(3)
}
```
