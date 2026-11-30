---
title: fun main
type: code
xp: 20
---

# Spiegazione
Un programma Kotlin parte dalla funzione `main`:

```kotlin
fun main() {
    println("Ciao!")
}
```

- `println` stampa e va a capo, `print` no
- il punto e virgola **non serve**
- i **template** inseriscono valori nelle stringhe: `"Ho $anni anni"` oppure, per le espressioni, `"Il doppio è ${anni * 2}"`

# Esempio
```kotlin
fun main() {
    val nome = "Kotlin"
    println("Ciao, $nome!")
    println("Lettere: ${nome.length}")
}
```

# Esercizio
Dentro `main` crea `val robot = "K-9"` e stampa:

```output
Il robot K-9 è acceso
Il nome ha 3 caratteri
```

Il 3 va calcolato con `robot.length`.

# Codice
```kotlin
fun main() {
    // scrivi qui
}
```

# Output atteso
```
Il robot K-9 è acceso
Il nome ha 3 caratteri
```

# Suggerimenti
1. `println("Il robot $robot è acceso")`
2. Per un'espressione nel template servono le graffe: `${robot.length}`.

# Soluzione
```kotlin
fun main() {
    val robot = "K-9"
    println("Il robot $robot è acceso")
    println("Il nome ha ${robot.length} caratteri")
}
```
