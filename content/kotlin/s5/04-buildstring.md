---
title: "Costruire testo: buildString"
type: code
xp: 25
---

# Spiegazione
Per costruire un testo pezzo per pezzo c'è `buildString`: dentro, `append` aggiunge:

```kotlin
val s = buildString {
    for (i in 1..3) append("ab")
    append('!')
}
// "ababab!"
```

# Esempio
```kotlin
val s = buildString {
    append("pixel")
    append(" code")
}
println(s.uppercase())
```

# Esercizio
Completa `quadrato(n: Int)`: n righe di n `#` separate da `"\n"` (senza a capo finale), con `buildString`.

# Codice
```kotlin
fun quadrato(n: Int): String {
    // scrivi qui
    return ""
}
```

# Test
```kotlin
eq("2", quadrato(2), "##\n##")
eq("3", quadrato(3), "###\n###\n###")
eq("0", quadrato(0), "")
```

# Suggerimenti
1. `append('#')` in un ciclo annidato.
2. Aggiungi `"\n"` solo tra le righe.

# Soluzione
```kotlin
fun quadrato(n: Int): String {
    return buildString {
        for (r in 0 until n) {
            if (r > 0) append("\n")
            for (c in 0 until n) append('#')
        }
    }
}
```
