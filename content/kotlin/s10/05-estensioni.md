---
title: "Funzioni di estensione"
type: code
xp: 25
---

# Spiegazione
Puoi **aggiungere** funzioni a tipi che esistono già, anche `String` o `Int`! Dentro, `this` è il valore su cui la chiami:

```kotlin
fun String.urla() = this.uppercase() + "!"
fun Int.pari() = this % 2 == 0

"ciao".urla()   // "CIAO!"
4.pari()        // true
```

# Esempio
```kotlin
fun Int.quadrato() = this * this

fun main() {
    println(7.quadrato())
}
```

# Esercizio
Scrivi le estensioni `String.vocali(): Int` (quante vocali a, e, i, o, u, ignorando le maiuscole) e `List<Int>.secondoMassimo(): Int` (il secondo valore più grande).

# Codice
```kotlin
// scrivi qui le funzioni
```

# Test
```kotlin
eq("vocali", "PixelCode".vocali(), 4)
eq("nessuna", "xyz".vocali(), 0)
eq("secondo", listOf(4, 9, 7, 1).secondoMassimo(), 7)
```

# Suggerimenti
1. `fun String.vocali(): Int { ... }`
2. `count { it in "aeiou" }`

# Soluzione
```kotlin
fun String.vocali(): Int {
    return this.lowercase().count { it in "aeiou" }
}

fun List<Int>.secondoMassimo(): Int {
    return this.sortedDescending()[1]
}
```
