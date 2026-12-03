---
title: "Ereditarietà: open"
type: code
xp: 25
---

# Spiegazione
In Kotlin le classi sono **chiuse**: per poterle estendere vanno dichiarate `open`, e così i metodi da ridefinire. La figlia indica la madre dopo i `:` e le passa i parametri:

```kotlin
open class Personaggio(val nome: String) {
    fun saluta() = "Ciao, sono $nome"
    open fun attacco() = 1
}

class Mago(nome: String) : Personaggio(nome) {
    override fun attacco() = 5
}
```

# Esempio
```kotlin
open class Animale {
    open fun verso() = "..."
}

class Gatto : Animale() {
    override fun verso() = "miao"
}
```

# Esercizio
Data la classe `Personaggio`, crea `Mago` con la proprietà `mana` (parte da 50), il metodo `incanta(costo: Int): Boolean` e `attacco()` che vale 5.

# Codice
```kotlin
open class Personaggio(val nome: String) {
    fun saluta() = "Ciao, sono $nome"
    open fun attacco() = 1
}

// scrivi qui la classe Mago
```

# Test
```kotlin
val m = Mago("Merlo")
eq("saluta ereditato", m.saluta(), "Ciao, sono Merlo")
eq("incanta", m.incanta(20), true)
eq("mana", m.mana, 30)
eq("non basta", m.incanta(40), false)
val p: Personaggio = m
eq("attacco", p.attacco(), 5)
```

# Suggerimenti
1. `class Mago(nome: String) : Personaggio(nome)`
2. `override fun attacco() = 5`

# Soluzione
```kotlin
open class Personaggio(val nome: String) {
    fun saluta() = "Ciao, sono $nome"
    open fun attacco() = 1
}

class Mago(nome: String) : Personaggio(nome) {
    var mana = 50

    fun incanta(costo: Int): Boolean {
        if (costo > mana) return false
        mana -= costo
        return true
    }

    override fun attacco() = 5
}
```
