---
title: "Lambda"
type: code
xp: 25
---

# Spiegazione
Una **lambda** è una funzione scritta al volo tra `{ }`. Il tipo di una funzione si scrive `(Int) -> Int`. Se c'è un solo parametro si può chiamare `it`:

```kotlin
val doppio: (Int) -> Int = { x -> x * 2 }
val triplo: (Int) -> Int = { it * 3 }
doppio(5)    // 10

fun applica(n: Int, f: (Int) -> Int) = f(n)
applica(4) { it + 1 }   // 5
```

# Esempio
```kotlin
val quadrato = { x: Int -> x * x }
println(quadrato(9))
```

# Esercizio
Scrivi `moltiplicatore(k: Int): (Int) -> Int` che restituisce una lambda, e `applicaNVolte(x: Int, n: Int, f: (Int) -> Int): Int` che applica `f` n volte.

# Codice
```kotlin
// scrivi qui le funzioni
```

# Test
```kotlin
eq("triplo", moltiplicatore(3)(5), 15)
eq("tre volte +2", applicaNVolte(1, 3) { it + 2 }, 7)
eq("raddoppi", applicaNVolte(1, 10, moltiplicatore(2)), 1024)
```

# Suggerimenti
1. `return { it * k }`
2. `repeat(n) { r = f(r) }`

# Soluzione
```kotlin
fun moltiplicatore(k: Int): (Int) -> Int {
    return { it * k }
}

fun applicaNVolte(x: Int, n: Int, f: (Int) -> Int): Int {
    var r = x
    repeat(n) { r = f(r) }
    return r
}
```
