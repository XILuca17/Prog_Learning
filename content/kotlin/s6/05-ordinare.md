---
title: "Ordinare"
type: code
xp: 25
---

# Spiegazione
- `lista.sorted()` / `sortedDescending()` restituiscono una **nuova** lista ordinata
- `lista.sort()` ordina una lista modificabile sul posto
- `distinct()` toglie i doppioni

# Esempio
```kotlin
val v = listOf(5, 20, 3)
println(v.sorted())
println(v)
```

# Esercizio
Completa `podio(punteggi: List<Int>)`: i 3 punteggi più alti, dal più alto (la lista originale non cambia).

# Codice
```kotlin
fun podio(punteggi: List<Int>): List<Int> {
    // scrivi qui
    return punteggi
}
```

# Test
```kotlin
val p = listOf(40, 90, 10, 70, 85)
eq("podio", podio(p), listOf(90, 85, 70))
eq("originale", p, listOf(40, 90, 10, 70, 85))
```

# Suggerimenti
1. `sortedDescending()`
2. Poi `.take(3)`.

# Soluzione
```kotlin
fun podio(punteggi: List<Int>): List<Int> {
    return punteggi.sortedDescending().take(3)
}
```
