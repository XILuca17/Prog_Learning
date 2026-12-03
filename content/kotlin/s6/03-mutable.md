---
title: "Liste che crescono: mutableListOf"
type: code
xp: 25
---

# Spiegazione
Per aggiungere e togliere serve una lista **modificabile**:

```kotlin
val zaino = mutableListOf<String>()
zaino.add("spada")
zaino.add("mappa")
zaino.remove("mappa")
zaino.contains("spada")   // true (oppure: "spada" in zaino)
```

`val` vuol dire che la variabile non cambia, ma la lista dentro sì.

# Esempio
```kotlin
val n = mutableListOf(1, 2)
n.add(3)
println(n)
```

# Esercizio
Completa `pari(numeri: List<Int>)`: una nuova lista con i soli pari (con un ciclo e `add`).

# Codice
```kotlin
fun pari(numeri: List<Int>): List<Int> {
    // scrivi qui
    return numeri
}
```

# Test
```kotlin
eq("pari", pari(listOf(1, 2, 3, 4, 6)), listOf(2, 4, 6))
eq("nessuno", pari(listOf(1, 3)), listOf<Int>())
```

# Suggerimenti
1. `val r = mutableListOf<Int>()`
2. `r.add(n)` se è pari.

# Soluzione
```kotlin
fun pari(numeri: List<Int>): List<Int> {
    val r = mutableListOf<Int>()
    for (n in numeri) {
        if (n % 2 == 0) r.add(n)
    }
    return r
}
```
