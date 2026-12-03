---
title: "Classi e oggetti"
type: code
xp: 25
---

# Spiegazione
Una **classe** è uno stampo. In Kotlin le proprietà si dichiarano direttamente nel **costruttore primario**, tra parentesi; gli oggetti si creano **senza** `new`:

```kotlin
class Eroe(val nome: String, var vita: Int = 100)

val ada = Eroe("Ada")
ada.vita -= 10
```

# Esempio
```kotlin
class Punto(val x: Int, val y: Int)

fun main() {
    val p = Punto(3, 4)
    println(p.x + p.y)
}
```

# Esercizio
Crea la classe `Pozione` con `nome` (non modificabile), `potenza` (non modificabile) e `usata` (modificabile, predefinito `false`).

# Codice
```kotlin
// scrivi qui la classe Pozione
```

# Test
```kotlin
val p = Pozione("cura", 20)
eq("nome", p.nome, "cura")
eq("potenza", p.potenza, 20)
eq("non usata", p.usata, false)
p.usata = true
eq("usata", p.usata, true)
```

# Suggerimenti
1. `class Pozione(val nome: String, ...)`
2. `var usata: Boolean = false`

# Soluzione
```kotlin
class Pozione(val nome: String, val potenza: Int, var usata: Boolean = false)
```
