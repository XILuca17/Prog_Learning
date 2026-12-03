---
title: "Mappe"
type: code
xp: 25
---

# Spiegazione
Una mappa associa chiavi e valori; le coppie si scrivono con `to`:

```kotlin
val prezzi = mutableMapOf("spada" to 50, "arco" to 30)
prezzi["spada"]          // 50
prezzi["scudo"] = 40     // aggiunge
"arco" in prezzi         // true
prezzi.size
```

# Esempio
```kotlin
val capitali = mapOf("Italia" to "Roma")
println(capitali["Italia"])
```

# Esercizio
Completa `drago()`: crea una mappa modificabile con `"vita"` → 100 e `"forza"` → 12, togli 30 alla vita, aggiungi `"livello"` → 5 e restituiscila.

# Codice
```kotlin
fun drago(): Map<String, Int> {
    // scrivi qui
    return mapOf()
}
```

# Test
```kotlin
eq("drago", drago(), mapOf("vita" to 70, "forza" to 12, "livello" to 5))
```

# Suggerimenti
1. `mutableMapOf("vita" to 100, ...)`
2. `d["vita"] = d.getValue("vita") - 30`

# Soluzione
```kotlin
fun drago(): Map<String, Int> {
    val d = mutableMapOf("vita" to 100, "forza" to 12)
    d["vita"] = d.getValue("vita") - 30
    d["livello"] = 5
    return d
}
```
