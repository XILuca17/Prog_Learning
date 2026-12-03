---
title: "Chiavi che mancano"
type: code
xp: 25
---

# Spiegazione
`mappa[chiave]` restituisce `null` se la chiave non c'è. L'operatore **Elvis** `?:` dà un valore di riserva:

```kotlin
prezzi["scudo"] ?: 0        // 0 se manca
prezzi.getOrDefault("scudo", 0)
```

# Esempio
```kotlin
val p = mapOf("mela" to 1)
println(p["pera"] ?: -1)
```

# Esercizio
Completa `prezzo(listino: Map<String, Int>, oggetto: String)`: il prezzo oppure -1, con `?:`.

# Codice
```kotlin
fun prezzo(listino: Map<String, Int>, oggetto: String): Int {
    // scrivi qui
    return 0
}
```

# Test
```kotlin
val l = mapOf("spada" to 50, "sasso" to 0)
eq("presente", prezzo(l, "spada"), 50)
eq("gratis", prezzo(l, "sasso"), 0)
eq("assente", prezzo(l, "arco"), -1)
```

# Suggerimenti
1. `listino[oggetto] ?: -1`
2. Una sola riga!

# Soluzione
```kotlin
fun prezzo(listino: Map<String, Int>, oggetto: String): Int {
    return listino[oggetto] ?: -1
}
```
