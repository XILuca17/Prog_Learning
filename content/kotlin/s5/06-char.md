---
title: "Caratteri e numeri"
type: code
xp: 25
---

# Spiegazione
- `c.isDigit()`, `c.isLetter()`, `c.uppercaseChar()`
- `c.digitToInt()` → il valore di una cifra
- `"42".toInt()` → 42 (errore se non è un numero); `"ciao".toIntOrNull()` → `null`

```kotlin
for (c in "R2D2") {
    if (c.isDigit()) ...
}
```

# Esempio
```kotlin
val n = "12".toInt()
println("${n * 2} ${'x'.isLetter()}")
```

# Esercizio
Completa `sommaCifre(s: String)`: la somma di tutte le cifre presenti nel testo (`"R2-D2"` → 4).

# Codice
```kotlin
fun sommaCifre(s: String): Int {
    // scrivi qui
    return -1
}
```

# Test
```kotlin
eq("R2-D2", sommaCifre("R2-D2"), 4)
eq("data", sommaCifre("3/12"), 6)
eq("nessuna", sommaCifre("ciao"), 0)
```

# Suggerimenti
1. `for (c in s)`
2. `if (c.isDigit()) t += c.digitToInt()`

# Soluzione
```kotlin
fun sommaCifre(s: String): Int {
    var t = 0
    for (c in s) {
        if (c.isDigit()) t += c.digitToInt()
    }
    return t
}
```
