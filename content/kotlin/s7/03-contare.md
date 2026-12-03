---
title: "Contare con una mappa"
type: code
xp: 25
---

# Spiegazione
```kotlin
val c = mutableMapOf<String, Int>()
for (p in parole) c[p] = (c[p] ?: 0) + 1
```

# Esempio
```kotlin
val c = mutableMapOf<Char, Int>()
for (l in "mamma") c[l] = (c[l] ?: 0) + 1
println(c)
```

# Esercizio
Completa `contaParole(frase: String)`: parola (minuscola) → quante volte compare.

# Codice
```kotlin
fun contaParole(frase: String): Map<String, Int> {
    // scrivi qui
    return mapOf()
}
```

# Test
```kotlin
eq("conteggi", contaParole("Il gatto e il topo"), mapOf("il" to 2, "gatto" to 1, "e" to 1, "topo" to 1))
```

# Suggerimenti
1. Spezza con `split(Regex("\\s+"))`.
2. `c[p] = (c[p] ?: 0) + 1`

# Soluzione
```kotlin
fun contaParole(frase: String): Map<String, Int> {
    val c = mutableMapOf<String, Int>()
    for (p in frase.lowercase().trim().split(Regex("\\s+"))) {
        c[p] = (c[p] ?: 0) + 1
    }
    return c
}
```
