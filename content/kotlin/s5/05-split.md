---
title: "Spezzare e unire"
type: code
xp: 25
---

# Spiegazione
- `s.split(" ")` spezza in una lista; `split(Regex("\\s+"))` spezza su uno o più spazi
- `lista.joinToString("-")` unisce

```kotlin
val p = "a,b,c".split(",")
p.joinToString(" / ")   // "a / b / c"
```

# Esempio
```kotlin
val p = "rosso verde blu".split(" ")
println("${p.size} ${p.joinToString("+")}")
```

# Esercizio
Completa `slug(titolo: String)`: minuscolo e parole unite da trattini (`"  Il Drago  Rosso "` → `"il-drago-rosso"`).

# Codice
```kotlin
fun slug(titolo: String): String {
    // scrivi qui
    return ""
}
```

# Test
```kotlin
eq("titolo", slug("  Il Drago  Rosso "), "il-drago-rosso")
eq("una parola", slug("Pixel"), "pixel")
```

# Suggerimenti
1. Prima `trim()` e `lowercase()`.
2. `split(Regex("\\s+"))` e poi `joinToString("-")`.

# Soluzione
```kotlin
fun slug(titolo: String): String {
    return titolo.trim().lowercase().split(Regex("\\s+")).joinToString("-")
}
```
