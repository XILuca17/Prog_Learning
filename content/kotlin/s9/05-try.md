---
title: "Gestire gli errori: try"
type: code
xp: 25
---

# Spiegazione
Quando qualcosa va storto Kotlin **lancia un'eccezione**. Con `try`/`catch` la si cattura. Anche `try` è un'**espressione**:

```kotlin
val n = try {
    "ciao".toInt()
} catch (e: NumberFormatException) {
    0
}
```

# Esempio
```kotlin
try {
    val v = listOf(1, 2)
    println(v[5])
} catch (e: IndexOutOfBoundsException) {
    println("fuori dalla lista")
}
```

# Esercizio
Completa `numeroOZero(testo: String)`: il numero, oppure 0 se il testo non è valido, usando `try`/`catch` e `toInt()`.

# Codice
```kotlin
fun numeroOZero(testo: String): Int {
    // scrivi qui
    return testo.toInt()
}
```

# Test
```kotlin
eq("valido", numeroOZero("42"), 42)
eq("spazi", numeroOZero(" 7 "), 7)
eq("non valido", numeroOZero("abc"), 0)
```

# Suggerimenti
1. `toInt()` lancia `NumberFormatException`.
2. `return try { ... } catch (e: NumberFormatException) { 0 }`

# Soluzione
```kotlin
fun numeroOZero(testo: String): Int {
    return try {
        testo.trim().toInt()
    } catch (e: NumberFormatException) {
        0
    }
}
```
