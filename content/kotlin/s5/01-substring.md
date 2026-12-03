---
title: "Lettere e lunghezza"
type: code
xp: 25
---

# Spiegazione
```kotlin
val s = "pixel"
s.length            // 5
s[0]                // 'p' (un Char)
s.substring(1, 4)   // "ixe" (da 1 incluso a 4 escluso)
s.take(2)           // "pi"
s.takeLast(2)       // "el"
```

# Esempio
```kotlin
val n = "Leonardo"
println("${n[0]} ${n.length}")
```

# Esercizio
Completa `codice(nome: String)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).

# Codice
```kotlin
fun codice(nome: String): String {
    // scrivi qui
    return ""
}
```

# Test
```kotlin
eq("Leonardo", codice("Leonardo"), "Leodo")
eq("Pixel", codice("Pixel"), "Pixel")
```

# Suggerimenti
1. `nome.take(3)`
2. `nome.takeLast(2)`

# Soluzione
```kotlin
fun codice(nome: String): String {
    return nome.take(3) + nome.takeLast(2)
}
```
