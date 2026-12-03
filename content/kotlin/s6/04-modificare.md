---
title: "Modificare una lista"
type: code
xp: 25
---

# Spiegazione
```kotlin
lista.add(0, x)       // inserisce in testa
lista.removeAt(0)     // toglie il primo e lo restituisce
lista[1] = y          // sostituisce
lista.indexOf(x)      // posizione o -1
```

# Esempio
```kotlin
val c = mutableListOf("Ada", "Bob")
c.add(0, "Zoe")
println(c)
```

# Esercizio
Completa `turno(coda: MutableList<String>, nuovo: String)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.

# Codice
```kotlin
fun turno(coda: MutableList<String>, nuovo: String): String {
    // scrivi qui
    return ""
}
```

# Test
```kotlin
val c = mutableListOf("Ada", "Bob")
eq("esce il primo", turno(c, "Cid"), "Ada")
eq("coda", c, listOf("Bob", "Cid"))
```

# Suggerimenti
1. `coda.add(nuovo)`
2. `removeAt(0)` restituisce l'elemento tolto.

# Soluzione
```kotlin
fun turno(coda: MutableList<String>, nuovo: String): String {
    coda.add(nuovo)
    return coda.removeAt(0)
}
```
