---
title: "Cicli annidati"
type: code
xp: 25
---

# Spiegazione
Un ciclo dentro l'altro. Per ripetere qualcosa un certo numero di volte c'è anche `repeat`:

```kotlin
for (r in 1..2) {
    for (c in 1..3) print("${r * c} ")
    println()
}
repeat(3) { print("*") }
```

# Esempio
```kotlin
for (i in 1..3) println("*".repeat(i))
```

# Esercizio
Stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati** (senza `"*".repeat`).

# Codice
```kotlin
fun main() {
    // scrivi qui
}
```

# Output atteso
```
****
***
**
*
```

# Suggerimenti
1. Il ciclo esterno: `for (r in 4 downTo 1)`.
2. Quello interno stampa `*` con `print` (senza a capo).

# Soluzione
```kotlin
fun main() {
    for (r in 4 downTo 1) {
        for (c in 1..r) {
            print("*")
        }
        println()
    }
}
```
