---
title: "Sicuri contro null"
type: code
xp: 25
---

# Spiegazione
In Kotlin una variabile può essere `null` **solo** se il tipo ha il `?`. Per usarla in sicurezza:

```kotlin
val nome: String? = null
nome?.length          // null invece di un errore
nome?.length ?: 0     // 0: il valore di riserva (Elvis)
if (nome != null) println(nome.length)   // qui è sicuro
"42".toIntOrNull()    // 42;  "ciao".toIntOrNull() → null
```

# Esempio
```kotlin
val s: String? = null
println(s?.length ?: -1)
```

# Esercizio
Completa `lunghezza(s: String?)`: la lunghezza oppure 0, e `somma(testi: List<String>)`: la somma dei testi che sono numeri validi, ignorando gli altri (usa `toIntOrNull()`).

# Codice
```kotlin
fun lunghezza(s: String?): Int {
    // scrivi qui
    return -1
}

fun somma(testi: List<String>): Int {
    // scrivi qui
    return -1
}
```

# Test
```kotlin
eq("testo", lunghezza("pixel"), 5)
eq("null", lunghezza(null), 0)
eq("somma", somma(listOf("3", "ciao", "4", "")), 7)
```

# Suggerimenti
1. `s?.length ?: 0`
2. `x.toIntOrNull() ?: 0`

# Soluzione
```kotlin
fun lunghezza(s: String?): Int {
    return s?.length ?: 0
}

fun somma(testi: List<String>): Int {
    var t = 0
    for (x in testi) t += x.toIntOrNull() ?: 0
    return t
}
```
