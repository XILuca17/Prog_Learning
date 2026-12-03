---
title: "val e var"
type: code
xp: 25
---

# Spiegazione
- `val` crea una variabile che **non può cambiare** (preferiscila sempre)
- `var` crea una variabile che può cambiare

Kotlin deduce il tipo da solo, ma puoi anche scriverlo:

```kotlin
val nome = "Ada"
var vite: Int = 3
vite -= 1
```

# Esempio
```kotlin
var oro = 50
oro += 10
println("Oro: " + oro)
```

# Esercizio
Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.

# Codice
```kotlin
fun main() {
    // scrivi qui
}
```

# Output atteso
```
Monete: 70
```

# Suggerimenti
1. Serve `var`, perché cambia.
2. `monete += 15` e `monete *= 2`.

# Soluzione
```kotlin
fun main() {
    var monete = 20
    monete += 15
    monete *= 2
    println("Monete: " + monete)
}
```
