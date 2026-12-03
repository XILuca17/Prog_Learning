---
title: "Combinare condizioni"
type: code
xp: 25
---

# Spiegazione
`&&` (e), `||` (o), `!` (non):

```kotlin
if (eta >= 12 && biglietto) { ... }
if (!piove) { ... }
```

# Esempio
```kotlin
val pioggia = false
println(!pioggia)
```

# Esercizio
Completa `puoEntrare(eta: Int, biglietto: Boolean)`: vero se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65.

# Codice
```kotlin
fun puoEntrare(eta: Int, biglietto: Boolean): Boolean {
    // scrivi qui
    return false
}
```

# Test
```kotlin
eq("ragazzo con biglietto", puoEntrare(14, true), true)
eq("ragazzo senza", puoEntrare(14, false), false)
eq("bambino", puoEntrare(8, true), false)
eq("anziano", puoEntrare(70, false), true)
```

# Suggerimenti
1. Due casi uniti da `||`.
2. Restituisci direttamente l'espressione.

# Soluzione
```kotlin
fun puoEntrare(eta: Int, biglietto: Boolean): Boolean {
    return (eta >= 12 && biglietto) || eta >= 65
}
```
