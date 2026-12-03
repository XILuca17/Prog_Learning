---
title: "Testo: i template"
type: code
xp: 25
---

# Spiegazione
Nelle stringhe, `$nome` inserisce una variabile e `${...}` un'espressione. Per i decimali c'è `"%.2f".format(x)`:

```kotlin
val nome = "Ada"
val lv = 7
"$nome lv$lv"           // "Ada lv7"
"${nome.length} lettere"
"%.2f".format(2.5)      // "2.50"
```

# Esempio
```kotlin
val nome = "Luna"
println("$nome ha ${nome.length} lettere")
```

# Esercizio
Completa `scheda(nome: String, livello: Int, oro: Double)` → ad esempio `"Luna lv4 - 12.50 oro"`.

# Codice
```kotlin
fun scheda(nome: String, livello: Int, oro: Double): String {
    // scrivi qui
    return ""
}
```

# Test
```kotlin
eq("Luna", scheda("Luna", 4, 12.5), "Luna lv4 - 12.50 oro")
eq("Bob", scheda("Bob", 10, 3.0), "Bob lv10 - 3.00 oro")
```

# Suggerimenti
1. `"$nome lv$livello - ${"%.2f".format(oro)} oro"`
2. Se esce la virgola al posto del punto, usa `"%.2f".format(java.util.Locale.ROOT, oro)`.

# Soluzione
```kotlin
fun scheda(nome: String, livello: Int, oro: Double): String {
    return "$nome lv$livello - ${"%.2f".format(java.util.Locale.ROOT, oro)} oro"
}
```
