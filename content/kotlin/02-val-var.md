---
title: val, var e tipi
type: predict
xp: 20
---

# Spiegazione
In Kotlin:

- `val` crea un valore che **non** può cambiare (preferiscilo!)
- `var` crea una variabile che può cambiare

Il tipo di solito viene dedotto, ma puoi scriverlo: `val x: Int = 5`.

Tipi comuni: `Int`, `Double`, `Boolean`, `String`, `Char`. Come in Java, la divisione tra `Int` è intera. Gli **intervalli** si scrivono `1..5` (5 incluso) e `1 until 5` (5 escluso).

# Esempio
```kotlin
var punti = 10
punti += 5
val media = punti / 2        // 7 (intero)
val vera = punti / 2.0       // 7.5
println("$punti $media $vera")
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```kotlin
fun main() {
    var x = 7
    val y = 2
    println(x / y)
    println(x % y)
    x *= 3
    println("$x ${x / 2.0}")
    var conta = 0
    for (i in 1..4) conta += i
    println(conta)
    println((1 until 4).count())
}
```

# Suggerimenti
1. 7 / 2 tra interi fa 3, il resto è 1.
2. Dopo `x *= 3`, x vale 21; 21 / 2.0 fa 10.5.
3. `1..4` include il 4: 1+2+3+4. `1 until 4` contiene 1, 2, 3.

# Soluzione
```
3
1
21 10.5
10
3
```
