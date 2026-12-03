---
title: "Ordinare e raggruppare"
type: code
xp: 25
---

# Spiegazione
```kotlin
parole.sortedBy { it.length }
giocatori.sortedWith(compareByDescending<G> { it.punti }.thenBy { it.nome })
parole.groupBy { it[0] }          // Map<Char, List<String>>
voti.maxByOrNull { it.value }
```

# Esempio
```kotlin
val g = listOf("Ada", "Bob", "Alan").groupBy { it[0] }
println(g)
```

# Esercizio
Completa `perLunghezza(v: List<String>)` (ordinate per lunghezza e, a parità, alfabetiche) e `perIniziale(nomi: List<String>)` con `groupBy`.

# Codice
```kotlin
fun perLunghezza(v: List<String>): List<String> {
    // scrivi qui
    return v
}

fun perIniziale(nomi: List<String>): Map<Char, List<String>> {
    // scrivi qui
    return mapOf()
}
```

# Test
```kotlin
eq("ordinate", perLunghezza(listOf("orco", "re", "elfo", "su")), listOf("re", "su", "elfo", "orco"))
val g = perIniziale(listOf("Ada", "Bob", "Alan"))
eq("A", g['A'], listOf("Ada", "Alan"))
eq("B", g['B'], listOf("Bob"))
```

# Suggerimenti
1. `sortedWith(compareBy<String> { it.length }.thenBy { it })`
2. `nomi.groupBy { it[0] }`

# Soluzione
```kotlin
fun perLunghezza(v: List<String>): List<String> {
    return v.sortedWith(compareBy<String> { it.length }.thenBy { it })
}

fun perIniziale(nomi: List<String>): Map<Char, List<String>> {
    return nomi.groupBy { it[0] }
}
```
