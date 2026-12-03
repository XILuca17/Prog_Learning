---
title: "Scegliere tra tanti: when"
type: code
xp: 25
---

# Spiegazione
`when` confronta un valore con tanti casi e, come `if`, **restituisce un valore**. `else` copre il resto:

```kotlin
val tipo = when (giorno) {
    6, 7 -> "weekend"
    1 -> "lunedì"
    else -> "feriale"
}
```

# Esempio
```kotlin
val voto = 7
println(when (voto) {
    9, 10 -> "ottimo"
    6, 7, 8 -> "buono"
    else -> "da rifare"
})
```

# Esercizio
Completa `valore(rarita: String)` con un `when`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.

# Codice
```kotlin
fun valore(rarita: String): Int {
    // scrivi qui
    return -1
}
```

# Test
```kotlin
eq("comune", valore("comune"), 1)
eq("raro", valore("raro"), 5)
eq("leggendario", valore("leggendario"), 20)
eq("altro", valore("boh"), 0)
```

# Suggerimenti
1. `return when (rarita) { ... }`
2. Più valori nello stesso caso, separati da virgola.

# Soluzione
```kotlin
fun valore(rarita: String): Int {
    return when (rarita) {
        "comune" -> 1
        "raro" -> 5
        "epico", "leggendario" -> 20
        else -> 0
    }
}
```
