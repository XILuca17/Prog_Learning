---
title: "Più casi: else if"
type: code
xp: 25
---

# Spiegazione
```kotlin
if (voto >= 9) return "ottimo"
else if (voto >= 6) return "sufficiente"
return "insufficiente"
```

# Esempio
```kotlin
val t = 18
if (t > 25) println("caldo")
else if (t > 15) println("mite")
else println("freddo")
```

# Esercizio
Completa `rango(punti: Int)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```kotlin
fun rango(punti: Int): String {
    // scrivi qui
    return ""
}
```

# Test
```kotlin
eq("95", rango(95), "oro")
eq("70", rango(70), "argento")
eq("55", rango(55), "bronzo")
eq("10", rango(10), "nessuno")
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. L'ultimo `return` copre il resto.

# Soluzione
```kotlin
fun rango(punti: Int): String {
    if (punti >= 90) return "oro"
    else if (punti >= 70) return "argento"
    else if (punti >= 50) return "bronzo"
    return "nessuno"
}
```
