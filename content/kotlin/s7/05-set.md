---
title: "Insiemi: Set"
type: code
xp: 25
---

# Spiegazione
Un `Set` non ha doppioni:

```kotlin
val visti = mutableSetOf<String>()
visti.add("a")     // true
visti.add("a")     // false: c'era già
"a" in visti       // true
setOf(1, 2) intersect setOf(2, 3)   // [2]
```

# Esempio
```kotlin
val l = "mamma".toSet()
println(l)
```

# Esercizio
Completa `primoRipetuto(v: List<String>): String?`: il primo elemento che compare per la seconda volta, oppure `null`.

# Codice
```kotlin
fun primoRipetuto(v: List<String>): String? {
    // scrivi qui
    return ""
}
```

# Test
```kotlin
eq("ripetuto", primoRipetuto(listOf("a", "b", "c", "b", "a")), "b")
eq("nessuno", primoRipetuto(listOf("x", "y")), null)
```

# Suggerimenti
1. `visti.add(x)` restituisce `false` se c'era già!
2. `String?` vuol dire che può essere `null`.

# Soluzione
```kotlin
fun primoRipetuto(v: List<String>): String? {
    val visti = mutableSetOf<String>()
    for (x in v) {
        if (!visti.add(x)) return x
    }
    return null
}
```
