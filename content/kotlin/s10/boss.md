---
title: "Boss: il Re di Kotlin"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss usa tutto il linguaggio moderno.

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
// scrivi qui la data class Giocatore e le funzioni
```

# Fase 1
Crea la `data class Giocatore(val nome: String, val punti: Int)` e la funzione `classifica(v: List<Giocatore>): List<String>`: i nomi per punti decrescenti (a parità, alfabetico).

# Test 1
```kotlin
eq("classifica", classifica(listOf(Giocatore("Bob", 5), Giocatore("Zoe", 9), Giocatore("Ada", 9))), listOf("Ada", "Zoe", "Bob"))
```

# Suggerimenti 1
1. `sortedWith(compareByDescending<Giocatore> { it.punti }.thenBy { it.nome })`
2. Poi `.map { it.nome }`.

# Fase 2
Aggiungi `migliore(v: List<Giocatore>): Giocatore?` e `media(v: List<Giocatore>): Double` (0 se vuota).

# Test 2
```kotlin
eq("migliore", migliore(listOf(Giocatore("Bob", 5), Giocatore("Ada", 9)))?.nome, "Ada")
eq("vuoto", migliore(listOf()), null)
eq("media", media(listOf(Giocatore("a", 4), Giocatore("b", 6))), 5.0)
eq("media vuota", media(listOf()), 0.0)
```

# Suggerimenti 2
1. `v.maxByOrNull { it.punti }`
2. `if (v.isEmpty()) 0.0 else v.map { it.punti }.average()`

# Fase 3
Aggiungi `promossi(v: List<Giocatore>, soglia: Int): Pair<List<String>, List<String>>`: con `partition`, i nomi di chi ha almeno la soglia e quelli degli altri.

# Test 3
```kotlin
val (si, no) = promossi(listOf(Giocatore("Ada", 9), Giocatore("Bob", 3), Giocatore("Cid", 6)), 6)
eq("promossi", si, listOf("Ada", "Cid"))
eq("bocciati", no, listOf("Bob"))
```

# Suggerimenti 3
1. `val (a, b) = v.partition { it.punti >= soglia }`
2. Poi `a.map { it.nome } to b.map { it.nome }`.

# Suggerimenti
1. `sortedWith(compareByDescending<Giocatore> { it.punti }.thenBy { it.nome })`
2. Poi `.map { it.nome }`.

# Soluzione
```kotlin
data class Giocatore(val nome: String, val punti: Int)

fun classifica(v: List<Giocatore>): List<String> {
    return v.sortedWith(compareByDescending<Giocatore> { it.punti }.thenBy { it.nome }).map { it.nome }
}

fun migliore(v: List<Giocatore>): Giocatore? = v.maxByOrNull { it.punti }

fun media(v: List<Giocatore>): Double {
    return if (v.isEmpty()) 0.0 else v.map { it.punti }.average()
}

fun promossi(v: List<Giocatore>, soglia: Int): Pair<List<String>, List<String>> {
    val (a, b) = v.partition { it.punti >= soglia }
    return a.map { it.nome } to b.map { it.nome }
}
```
