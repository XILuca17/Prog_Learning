---
title: "Classi astratte"
type: code
xp: 25
---

# Spiegazione
Una classe `abstract` non si può creare direttamente; i suoi membri `abstract` non hanno corpo e le figlie **devono** scriverli:

```kotlin
abstract class Forma {
    abstract fun area(): Double
    fun descrivi() = "area ${area()}"
}
class Quadrato(val lato: Double) : Forma() {
    override fun area() = lato * lato
}
```

# Esempio
```kotlin
abstract class Suono {
    abstract fun emetti(): String
}
```

# Esercizio
Data la classe astratta `Forma`, crea `Cerchio(r)` (area `3.14 * r * r`) e `Rett(b, h)` e la funzione `areaTotale(forme: List<Forma>): Double`.

# Codice
```kotlin
abstract class Forma {
    abstract fun area(): Double
}

// scrivi qui Cerchio, Rett e areaTotale
```

# Test
```kotlin
eq("cerchio", Cerchio(10.0).area(), 314.0)
eq("totale", areaTotale(listOf(Cerchio(10.0), Rett(2.0, 3.0))), 320.0)
eq("vuoto", areaTotale(listOf()), 0.0)
```

# Suggerimenti
1. Ogni figlia: `override fun area() = ...`
2. La figlia scrive `: Forma()`.

# Soluzione
```kotlin
abstract class Forma {
    abstract fun area(): Double
}

class Cerchio(val r: Double) : Forma() {
    override fun area() = 3.14 * r * r
}

class Rett(val b: Double, val h: Double) : Forma() {
    override fun area() = b * h
}

fun areaTotale(forme: List<Forma>): Double {
    var t = 0.0
    for (f in forme) t += f.area()
    return t
}
```
