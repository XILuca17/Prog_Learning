---
title: "Confrontare stringhe"
type: code
xp: 25
---

# Spiegazione
In Kotlin `==` tra stringhe confronta il **testo**. Per ignorare maiuscole e minuscole: `equals(altra, ignoreCase = true)`. `trim()` toglie gli spazi ai lati:

```kotlin
"ciao" == "ciao"                          // true
"Ciao".equals("CIAO", ignoreCase = true)  // true
"  re ".trim()                            // "re"
```

# Esempio
```kotlin
val s = "drago"
println(s == "drago")
```

# Esercizio
Completa `stessaParola(a: String, b: String)`: vero se sono uguali ignorando maiuscole e spazi ai lati.

# Codice
```kotlin
fun stessaParola(a: String, b: String): Boolean {
    // scrivi qui
    return a == b
}
```

# Test
```kotlin
eq("maiuscole", stessaParola("Drago", "DRAGO"), true)
eq("spazi", stessaParola("  elfo ", "Elfo"), true)
eq("diverse", stessaParola("orco", "orchi"), false)
```

# Suggerimenti
1. `a.trim()` toglie gli spazi.
2. `equals(..., ignoreCase = true)`

# Soluzione
```kotlin
fun stessaParola(a: String, b: String): Boolean {
    return a.trim().equals(b.trim(), ignoreCase = true)
}
```
