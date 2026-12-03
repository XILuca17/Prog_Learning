---
title: "Vero o falso: Boolean"
type: code
xp: 25
---

# Spiegazione
I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `Boolean`: `true` o `false`.

```kotlin
val vite = 0
val sconfitto = vite == 0   // true
```

# Esempio
```kotlin
println(5 > 3)
```

# Esercizio
Completa `sconfitto(vite: Int)`: vero se le vite sono 0 o meno.

# Codice
```kotlin
fun sconfitto(vite: Int): Boolean {
    // scrivi qui
    return false
}
```

# Test
```kotlin
eq("0 vite", sconfitto(0), true)
eq("3 vite", sconfitto(3), false)
eq("-1", sconfitto(-1), true)
```

# Suggerimenti
1. `return vite <= 0`
2. Il confronto è già un `Boolean`.

# Soluzione
```kotlin
fun sconfitto(vite: Int): Boolean {
    return vite <= 0
}
```
