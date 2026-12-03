---
title: "Leggere il codice"
type: predict
xp: 20
---

# Spiegazione
Ricorda: tra interi `/` è intera; `print` non va a capo; nei template `$x` inserisce il valore.

# Esempio
```kotlin
print("a")
println("b")
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```kotlin
fun main() {
    val x = 7
    val y = 2
    println(x / y)
    println(x % y)
    println(x.toDouble() / y)
    println("$x + $y = ${x + y}")
    println(x > y)
    print("A")
    println("B")
}
```

# Suggerimenti
1. `x.toDouble() / y` fa 3.5.
2. `"$x + $y"` stampa i valori, `${x + y}` calcola.

# Soluzione
```
3
1
3.5
7 + 2 = 9
true
AB
```
