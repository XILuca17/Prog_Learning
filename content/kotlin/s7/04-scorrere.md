---
title: "Scorrere una mappa"
type: code
xp: 25
---

# Spiegazione
```kotlin
for ((nome, voto) in voti) println("$nome: $voto")
voti.toSortedMap()     // le stesse coppie, con le chiavi in ordine
voti.keys              // le chiavi
voti.values            // i valori
```

# Esempio
```kotlin
val m = mapOf("b" to 2, "a" to 1)
for ((k, v) in m.toSortedMap()) println("$k=$v")
```

# Esercizio
Completa `promossi(voti: Map<String, Int>)`: la lista dei nomi con voto almeno 6, in ordine alfabetico.

# Codice
```kotlin
fun promossi(voti: Map<String, Int>): List<String> {
    // scrivi qui
    return listOf()
}
```

# Test
```kotlin
eq("promossi", promossi(mapOf("Zoe" to 7, "Bob" to 5, "Ada" to 6, "Cid" to 10)), listOf("Ada", "Cid", "Zoe"))
```

# Suggerimenti
1. `for ((nome, voto) in voti.toSortedMap())`
2. Aggiungi a una lista modificabile.

# Soluzione
```kotlin
fun promossi(voti: Map<String, Int>): List<String> {
    val r = mutableListOf<String>()
    for ((nome, voto) in voti.toSortedMap()) {
        if (voto >= 6) r.add(nome)
    }
    return r
}
```
