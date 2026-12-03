---
title: "Metodi degli oggetti"
type: code
xp: 25
---

# Spiegazione
Dentro le `{ }` della classe si scrivono le funzioni dell'oggetto (**metodi**), che usano le sue proprietà:

```kotlin
class Rettangolo(val base: Int, val altezza: Int) {
    fun area() = base * altezza
}
Rettangolo(3, 4).area()   // 12
```

# Esempio
```kotlin
class Contatore {
    var n = 0
    fun incrementa() { n++ }
}
```

# Esercizio
Crea la classe `Rettangolo(base, altezza)` con i metodi `area()`, `perimetro()` e `quadrato()`.

# Codice
```kotlin
// scrivi qui la classe Rettangolo
```

# Test
```kotlin
val r = Rettangolo(3, 4)
eq("area", r.area(), 12)
eq("perimetro", r.perimetro(), 14)
eq("non quadrato", r.quadrato(), false)
eq("quadrato", Rettangolo(2, 2).quadrato(), true)
```

# Suggerimenti
1. I metodi vanno tra le `{ }` della classe.
2. Usano direttamente `base` e `altezza`.

# Soluzione
```kotlin
class Rettangolo(val base: Int, val altezza: Int) {
    fun area() = base * altezza

    fun perimetro() = 2 * (base + altezza)

    fun quadrato() = base == altezza
}
```
