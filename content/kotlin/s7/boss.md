---
title: "Boss: il bibliotecario oscuro"
type: boss
xp: 120
---

# Spiegazione
Il bibliotecario archivia tutto in mappe.

# Esempio
```kotlin
fun main() {
    // scrivi qui
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```kotlin
// scrivi qui le funzioni
```

# Fase 1
Scrivi `perIniziale(nomi: List<String>): Map<Char, List<String>>` (nell'ordine originale) con un ciclo.

# Test 1
```kotlin
val g = perIniziale(listOf("Ada", "Bob", "Alan"))
eq("A", g['A'], listOf("Ada", "Alan"))
eq("B", g['B'], listOf("Bob"))
```

# Suggerimenti 1
1. Una `mutableMapOf<Char, MutableList<String>>()`.
2. `g.getOrPut(n[0]) { mutableListOf() }.add(n)`

# Fase 2
Aggiungi `piuFrequente(v: List<String>): String?` (a parità, il primo in ordine alfabetico).

# Test 2
```kotlin
eq("frequente", piuFrequente(listOf("b", "a", "b", "a", "c")), "a")
```

# Suggerimenti 2
1. Conta, poi scorri `toSortedMap()`.
2. Aggiorna solo se il conteggio è strettamente maggiore.

# Fase 3
Aggiungi `mancanti(richiesti: List<String>, posseduti: List<String>): List<String>`: i richiesti non posseduti, ordinati e senza doppioni.

# Test 3
```kotlin
eq("mancanti", mancanti(listOf("mappa", "corda", "torcia", "mappa"), listOf("corda")), listOf("mappa", "torcia"))
```

# Suggerimenti 3
1. `richiesti.toSet() - posseduti.toSet()`
2. Poi `.sorted()`.

# Suggerimenti
1. Una `mutableMapOf<Char, MutableList<String>>()`.
2. `g.getOrPut(n[0]) { mutableListOf() }.add(n)`

# Soluzione
```kotlin
fun perIniziale(nomi: List<String>): Map<Char, List<String>> {
    val g = mutableMapOf<Char, MutableList<String>>()
    for (n in nomi) g.getOrPut(n[0]) { mutableListOf() }.add(n)
    return g
}

fun piuFrequente(v: List<String>): String? {
    val c = mutableMapOf<String, Int>()
    for (x in v) c[x] = (c[x] ?: 0) + 1
    var best: String? = null
    var n = 0
    for ((k, conta) in c.toSortedMap()) {
        if (conta > n) {
            best = k
            n = conta
        }
    }
    return best
}

fun mancanti(richiesti: List<String>, posseduti: List<String>): List<String> {
    return (richiesti.toSet() - posseduti.toSet()).sorted()
}
```
