---
title: "Il primo programma"
type: code
xp: 25
---

# Spiegazione
Un programma Kotlin parte dalla funzione `main`. Per stampare una riga si usa `println`:

```kotlin
fun main() {
    println("Ciao!")
    println(3 * 7)
}
```

Niente `;` alla fine delle righe!

# Esempio
```kotlin
fun main() {
    println("Benvenuto in PixelCode")
}
```

# Esercizio
Stampa due righe: `Ciao, mondo!` e poi `Il risultato è 21` (calcola `3 * 7` nel codice, unendolo al testo con `+`).

# Codice
```kotlin
fun main() {
    // scrivi qui
}
```

# Output atteso
```
Ciao, mondo!
Il risultato è 21
```

# Suggerimenti
1. `println("Il risultato è " + 3 * 7)`
2. Tutto va dentro `fun main() { ... }`.

# Soluzione
```kotlin
fun main() {
    println("Ciao, mondo!")
    println("Il risultato è " + 3 * 7)
}
```
