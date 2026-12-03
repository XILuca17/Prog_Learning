---
title: "Boss: il quartiermastro"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro gestisce l'inventario della nave.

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
Scrivi `media(v: List<Int>): Double` (0 se vuota).

# Test 1
```kotlin
eq("media", media(listOf(6, 7, 8, 10)), 7.75)
eq("vuota", media(listOf()), 0.0)
```

# Suggerimenti 1
1. `v.isEmpty()`
2. `v.sum().toDouble() / v.size`

# Fase 2
Aggiungi `aggiungiUnico(lista: MutableList<String>, oggetto: String): MutableList<String>`: aggiunge solo se manca e restituisce la lista.

# Test 2
```kotlin
eq("aggiunto", aggiungiUnico(mutableListOf("a"), "b"), listOf("a", "b"))
eq("doppione", aggiungiUnico(mutableListOf("a"), "a"), listOf("a"))
```

# Suggerimenti 2
1. `if (oggetto !in lista)`
2. Poi `return lista`.

# Fase 3
Aggiungi `unisciOrdinate(a: List<Int>, b: List<Int>): List<Int>`: tutti gli elementi, ordinati.

# Test 3
```kotlin
eq("unite", unisciOrdinate(listOf(5, 1), listOf(3, 9)), listOf(1, 3, 5, 9))
```

# Suggerimenti 3
1. `a + b` unisce due liste.
2. Poi `.sorted()`.

# Suggerimenti
1. `v.isEmpty()`
2. `v.sum().toDouble() / v.size`

# Soluzione
```kotlin
fun media(v: List<Int>): Double {
    if (v.isEmpty()) return 0.0
    return v.sum().toDouble() / v.size
}

fun aggiungiUnico(lista: MutableList<String>, oggetto: String): MutableList<String> {
    if (oggetto !in lista) lista.add(oggetto)
    return lista
}

fun unisciOrdinate(a: List<Int>, b: List<Int>): List<Int> {
    return (a + b).sorted()
}
```
