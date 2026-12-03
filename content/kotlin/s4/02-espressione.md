---
title: "Funzioni in una riga"
type: code
xp: 25
---

# Spiegazione
Se una funzione restituisce solo un'espressione, si può scrivere con `=` (e il tipo del risultato si può omettere):

```kotlin
fun doppio(n: Int) = n * 2
fun pari(n: Int) = n % 2 == 0
```

# Esempio
```kotlin
fun quadrato(x: Int) = x * x

fun main() {
    println(quadrato(9))
}
```

# Esercizio
Scrivi **in una riga** (con `=`) `cubo(n: Int)`, `media(a: Double, b: Double)` e `iniziale(nome: String)` (la prima lettera, come `Char`).

# Codice
```kotlin
// scrivi qui le funzioni
```

# Test
```kotlin
eq("cubo", cubo(3), 27)
eq("media", media(3.0, 4.0), 3.5)
eq("iniziale", iniziale("Ada"), 'A')
```

# Suggerimenti
1. `fun cubo(n: Int) = n * n * n`
2. `nome[0]` è la prima lettera.

# Soluzione
```kotlin
fun cubo(n: Int) = n * n * n

fun media(a: Double, b: Double) = (a + b) / 2

fun iniziale(nome: String) = nome[0]
```
