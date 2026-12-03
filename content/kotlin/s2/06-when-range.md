---
title: "when con intervalli e condizioni"
type: code
xp: 25
---

# Spiegazione
Nei casi di `when` puoi usare gli **intervalli** con `in`, oppure scrivere `when` senza argomento e mettere condizioni:

```kotlin
when (eta) {
    in 0..12 -> "bambino"
    in 13..17 -> "ragazzo"
    else -> "adulto"
}

when {
    x < 0 -> "negativo"
    x % 2 == 0 -> "pari"
    else -> "dispari"
}
```

# Esempio
```kotlin
val ora = 14
println(when (ora) {
    in 6..11 -> "mattina"
    in 12..17 -> "pomeriggio"
    else -> "sera"
})
```

# Esercizio
Completa `taglia(cm: Int)` con `when` e intervalli: fino a 140 → `"S"`, da 141 a 170 → `"M"`, da 171 a 190 → `"L"`, sopra → `"XL"`.

# Codice
```kotlin
fun taglia(cm: Int): String {
    // scrivi qui
    return ""
}
```

# Test
```kotlin
eq("130", taglia(130), "S")
eq("141", taglia(141), "M")
eq("190", taglia(190), "L")
eq("200", taglia(200), "XL")
```

# Suggerimenti
1. `in 141..170 -> "M"`
2. L'intervallo `a..b` include entrambi gli estremi.

# Soluzione
```kotlin
fun taglia(cm: Int): String {
    return when (cm) {
        in 0..140 -> "S"
        in 141..170 -> "M"
        in 171..190 -> "L"
        else -> "XL"
    }
}
```
