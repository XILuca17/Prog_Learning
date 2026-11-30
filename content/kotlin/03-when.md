---
title: if e when
type: bug
xp: 25
---

# Spiegazione
In Kotlin `if` è un'**espressione**: restituisce un valore.

```kotlin
val tipo = if (n % 2 == 0) "pari" else "dispari"
```

`when` sostituisce lo switch ed è molto potente:

```kotlin
fun descrivi(n: Int): String = when {
    n < 0 -> "negativo"
    n == 0 -> "zero"
    n in 1..9 -> "piccolo"
    else -> "grande"
}
```

Le funzioni con un solo valore da restituire si possono scrivere con `=` dopo la firma.

# Esempio
```kotlin
fun voto(p: Int) = when (p) {
    in 90..100 -> "A"
    in 70..89 -> "B"
    else -> "C"
}
```

# Esercizio
`fizzBuzz(n)` deve restituire `"FizzBuzz"` se n è divisibile per 3 **e** per 5, `"Fizz"` se solo per 3, `"Buzz"` se solo per 5, altrimenti il numero come testo. C'è un bug di ordine e uno di operatore.

# Codice
```kotlin
fun fizzBuzz(n: Int): String = when {
    n % 3 == 0 -> "Fizz"
    n % 5 == 0 -> "Buzz"
    n % 3 == 0 || n % 5 == 0 -> "FizzBuzz"
    else -> n.toString()
}
```

# Test
```kotlin
eq("1", fizzBuzz(1), "1")
eq("3", fizzBuzz(3), "Fizz")
eq("5", fizzBuzz(5), "Buzz")
eq("15", fizzBuzz(15), "FizzBuzz")
eq("30", fizzBuzz(30), "FizzBuzz")
eq("7", fizzBuzz(7), "7")
```

# Suggerimenti
1. `when` sceglie il **primo** ramo vero: il caso più specifico deve venire prima.
2. "Divisibile per 3 **e** per 5" si scrive con `&&`, non con `||`.

# Soluzione
```kotlin
fun fizzBuzz(n: Int): String = when {
    n % 3 == 0 && n % 5 == 0 -> "FizzBuzz"
    n % 3 == 0 -> "Fizz"
    n % 5 == 0 -> "Buzz"
    else -> n.toString()
}
```
