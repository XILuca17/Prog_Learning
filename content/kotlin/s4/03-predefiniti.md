---
title: "Parametri predefiniti e con nome"
type: code
xp: 25
---

# Spiegazione
Un parametro può avere un **valore predefinito**. Chiamando, puoi indicare i parametri **per nome**, anche in ordine diverso:

```kotlin
fun saluta(nome: String, saluto: String = "Ciao") = "$saluto, $nome!"

saluta("Ada")                     // "Ciao, Ada!"
saluta("Ada", saluto = "Salve")   // "Salve, Ada!"
```

# Esempio
```kotlin
fun potenza(b: Int, e: Int = 2): Int {
    var r = 1
    repeat(e) { r *= b }
    return r
}
```

# Esercizio
Scrivi `barra(pieni: Int, totale: Int = 10, simbolo: Char = '#')`: `pieni` simboli seguiti da trattini fino a `totale` (`barra(3, 5)` → `"###--"`).

# Codice
```kotlin
// scrivi qui le funzioni
```

# Test
```kotlin
eq("predefiniti", barra(3), "###-------")
eq("totale", barra(3, 5), "###--")
eq("per nome", barra(2, simbolo = '*', totale = 4), "**--")
```

# Suggerimenti
1. `simbolo.toString().repeat(pieni)`
2. I predefiniti: `totale: Int = 10`.

# Soluzione
```kotlin
fun barra(pieni: Int, totale: Int = 10, simbolo: Char = '#'): String {
    return simbolo.toString().repeat(pieni) + "-".repeat(totale - pieni)
}
```
