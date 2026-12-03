---
title: "Divisione intera e decimali"
type: code
xp: 25
---

# Spiegazione
Tra due `Int`, `/` è una divisione **intera** e `%` dà il resto. Per i decimali serve un `Double`: si converte con `.toDouble()`.

Per farlo controllare dal gioco, scriverai delle **funzioni**:

```kotlin
fun media(a: Int, b: Int): Double {
    return (a + b).toDouble() / 2
}
```

# Esempio
```kotlin
println(17 / 5)     // 3
println(17 % 5)     // 2
println(17 / 5.0)   // 3.4
```

# Esercizio
Completa `minutiAvanzati(totale: Int)` (i minuti che restano tolte le ore piene) e `media(a: Int, b: Int)` (con la virgola).

# Codice
```kotlin
fun minutiAvanzati(totale: Int): Int {
    // scrivi qui
    return -1
}

fun media(a: Int, b: Int): Double {
    // scrivi qui
    return 0.0
}
```

# Test
```kotlin
eq("135 minuti", minutiAvanzati(135), 15)
eq("60 minuti", minutiAvanzati(60), 0)
eq("media 3 e 4", media(3, 4), 3.5)
```

# Suggerimenti
1. `totale % 60`
2. `(a + b).toDouble() / 2`

# Soluzione
```kotlin
fun minutiAvanzati(totale: Int): Int {
    return totale % 60
}

fun media(a: Int, b: Int): Double {
    return (a + b).toDouble() / 2
}
```
