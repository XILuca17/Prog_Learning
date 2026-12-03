---
title: "Membri della classe: companion object"
type: code
xp: 25
---

# Spiegazione
Kotlin non ha `static`: ciò che appartiene alla **classe** (e non al singolo oggetto) va in un `companion object`. Si usa con `NomeClasse.membro`:

```kotlin
class Mostro {
    companion object {
        var creati = 0
    }
    init { creati++ }
}
```

# Esempio
```kotlin
class Punti {
    companion object {
        const val MASSIMO = 999
    }
}
```

# Esercizio
Crea la classe `Biglietto` con un `companion object` che contiene `var prossimo = 100`, e la proprietà `val numero` che a ogni nuovo biglietto vale il numero successivo (100, 101, 102…).

# Codice
```kotlin
class Biglietto {
    // scrivi qui
}
```

# Test
```kotlin
val a = Biglietto()
val b = Biglietto()
val c = Biglietto()
eq("primo", a.numero, 100)
eq("terzo", c.numero, 102)
eq("prossimo", Biglietto.prossimo, 103)
```

# Suggerimenti
1. `companion object { var prossimo = 100 }`
2. `val numero = prossimo++`

# Soluzione
```kotlin
class Biglietto {
    val numero = prossimo++

    companion object {
        var prossimo = 100
    }
}
```
