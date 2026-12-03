---
title: "Interfacce"
type: code
xp: 25
---

# Spiegazione
Un'**interfaccia** elenca dei membri che una classe promette di avere. Una classe può implementarne **più** di una (senza parentesi dopo il nome):

```kotlin
interface Volante {
    fun vola(): String
}
class Drago : Volante {
    override fun vola() = "il drago vola"
}
```

# Esempio
```kotlin
interface Saluto {
    fun ciao(): String
}

class Gatto : Saluto {
    override fun ciao() = "miao"
}
```

# Esercizio
Crea l'interfaccia `Incantesimo` con `costo(): Int` e `nome(): String`, le classi `Fuoco` (costo 5, nome `"fuoco"`) e `Gelo` (costo 3, `"gelo"`), e la funzione `costoTotale(v: List<Incantesimo>): Int`.

# Codice
```kotlin
// scrivi qui l'interfaccia, le classi e costoTotale
```

# Test
```kotlin
val i: Incantesimo = Fuoco()
eq("fuoco", i.costo(), 5)
eq("gelo nome", Gelo().nome(), "gelo")
eq("totale", costoTotale(listOf(Fuoco(), Gelo(), Gelo())), 11)
```

# Suggerimenti
1. `class Fuoco : Incantesimo`
2. I metodi implementati usano `override`.

# Soluzione
```kotlin
interface Incantesimo {
    fun costo(): Int
    fun nome(): String
}

class Fuoco : Incantesimo {
    override fun costo() = 5
    override fun nome() = "fuoco"
}

class Gelo : Incantesimo {
    override fun costo() = 3
    override fun nome() = "gelo"
}

fun costoTotale(v: List<Incantesimo>): Int {
    var t = 0
    for (i in v) t += i.costo()
    return t
}
```
