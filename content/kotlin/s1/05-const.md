---
title: "Costanti: const val"
type: code
xp: 25
---

# Spiegazione
Le costanti fisse del programma si scrivono `const val`, fuori dalle funzioni, con il nome in MAIUSCOLO:

```kotlin
const val VITA_MASSIMA = 100
```

# Esempio
```kotlin
const val PI_GRECO = 3.14159

fun main() {
    println(2 * PI_GRECO)
}
```

# Esercizio
Dichiara `const val SECONDI_ORA = 3600` e completa `secondi(ore: Int, minuti: Int)` usandola.

# Codice
```kotlin
fun secondi(ore: Int, minuti: Int): Int {
    // scrivi qui
    return 0
}
```

# Test
```kotlin
eq("costante", SECONDI_ORA, 3600)
eq("1h30", secondi(1, 30), 5400)
eq("0h1", secondi(0, 1), 60)
```

# Suggerimenti
1. `const val SECONDI_ORA = 3600` fuori dalla funzione.
2. Un minuto sono 60 secondi.

# Soluzione
```kotlin
const val SECONDI_ORA = 3600

fun secondi(ore: Int, minuti: Int): Int {
    return ore * SECONDI_ORA + minuti * 60
}
```
