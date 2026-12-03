---
title: "Cercare: indexOf e contains"
type: code
xp: 25
---

# Spiegazione
```kotlin
"banana".indexOf("nan")      // 2
"banana".indexOf("x")        // -1 (non c'è)
"banana".indexOf("a", 2)     // 3 (cerca da 2 in poi)
"banana".contains("ana")     // true
"banana".replace("a", "o")   // "bonono"
```

# Esempio
```kotlin
val f = "il drago rosso"
println("${f.contains("drago")} ${f.indexOf("rosso")}")
```

# Esercizio
Completa `conta(testo: String, parola: String)`: quante volte compare `parola` (anche sovrapposta), con `indexOf`.

# Codice
```kotlin
fun conta(testo: String, parola: String): Int {
    // scrivi qui
    return -1
}
```

# Test
```kotlin
eq("an", conta("banana", "an"), 2)
eq("sovrapposte", conta("aaa", "aa"), 2)
eq("nessuna", conta("ciao", "x"), 0)
```

# Suggerimenti
1. Un ciclo finché `indexOf` non dà -1.
2. Riparti da `pos + 1`.

# Soluzione
```kotlin
fun conta(testo: String, parola: String): Int {
    var n = 0
    var pos = testo.indexOf(parola)
    while (pos != -1) {
        n++
        pos = testo.indexOf(parola, pos + 1)
    }
    return n
}
```
